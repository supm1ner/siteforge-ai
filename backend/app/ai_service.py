import html as html_lib
import json
import re
import uuid
from pathlib import Path
from typing import Any

import httpx

from .config import settings
from .demo_blueprints import build_demo_studio_site
from .design_direction import draw_design_direction
from .html_validator import sanitize_section_html, validate_site_blocks
from .media_library import fetch_photos_for_prompt

SKILL_PATH = Path(__file__).resolve().parent / "skills" / "site_design_skill.md"
REGISTRY_PATH = Path(__file__).resolve().parents[2] / "library" / "registry.json"


def load_design_skill() -> str:
    if SKILL_PATH.exists():
        return SKILL_PATH.read_text(encoding="utf-8")
    return ""


def load_library_summary() -> str:
    if not REGISTRY_PATH.exists():
        return ""
    try:
        data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        cats = data.get("vue_bits_categories", {})
        effects = [f"{e['id']} ({e['themeKey']}={e['value']})" for e in data.get("siteforge_effects", [])]
        return (
            f"Библиотека Vue Bits ({data.get('vue_bits_total', 0)} компонентов: {cats}). "
            f"Активные эффекты конструктора: {', '.join(effects)}."
        )
    except Exception:
        return ""


def _strip_think_and_fences(text: str) -> str:
    cleaned = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()
    fence = re.match(r"^```(?:xml|html|json)?\s*(.*?)\s*```$", cleaned, flags=re.DOTALL)
    if fence:
        return fence.group(1).strip()
    return cleaned


def _extract_json(text: str) -> dict[str, Any]:
    cleaned = _strip_think_and_fences(text)
    brace = re.search(r"(\{.*\})", cleaned, re.DOTALL)
    if brace:
        cleaned = brace.group(1)
    return json.loads(cleaned)


def _parse_attr(attr_str: str, name: str, default: str = "") -> str:
    m = re.search(rf'\b{name}=(["\'])(.*?)\1', attr_str)
    return m.group(2).strip() if m else default


def _parse_xml_site_response(text: str) -> dict[str, Any]:
    """Extract <title>, <theme>, and bespoke <block ...><html></block> sections."""
    cleaned = _strip_think_and_fences(text)
    if "<block " not in cleaned:
        return _extract_json(cleaned)

    title_m = re.search(r"<title>(.*?)</title>", cleaned, flags=re.DOTALL | re.IGNORECASE)
    title = title_m.group(1).strip() if title_m else ""

    theme: dict[str, Any] = {}
    theme_m = re.search(r"<theme>(.*?)</theme>", cleaned, flags=re.DOTALL | re.IGNORECASE)
    if theme_m:
        try:
            theme = json.loads(re.sub(r"```(?:json)?|```", "", theme_m.group(1)).strip())
        except Exception:
            theme = {}

    blocks: list[dict[str, Any]] = []
    for idx, m in enumerate(re.finditer(r"<block\b([^>]*)>(.*?)</block>", cleaned, flags=re.DOTALL | re.IGNORECASE)):
        attrs, inner_html = m.group(1), m.group(2).strip()
        inner_html = re.sub(r"^```(?:html)?\s*|\s*```$", "", inner_html, flags=re.DOTALL).strip()
        if not inner_html:
            continue
        b_id = _parse_attr(attrs, "id") or f"b{idx + 1}_{uuid.uuid4().hex[:4]}"
        cat = _parse_attr(attrs, "category") or "section"
        name = _parse_attr(attrs, "name") or f"Секция {idx + 1}"
        blocks.append(
            {
                "id": b_id,
                "type": "section",
                "data": {"name": name, "category": cat, "html": inner_html},
            }
        )

    if not blocks:
        raise ValueError("No valid <block> tags parsed")

    return {"title": title, "theme": theme, "blocks": blocks}


def _normalize_site_payload(
    raw: dict[str, Any],
    fallback_prompt: str,
    niche: str | None = None,
    style: str | None = None,
    brand_name: str | None = None,
    colors: dict[str, str] | None = None,
    effects: dict[str, str] | None = None,
) -> dict[str, Any]:
    fallback = build_demo_studio_site(
        fallback_prompt, niche=niche, style=style, brand_name=brand_name, colors=colors
    )
    title = str(raw.get("title") or fallback["title"])[:120]

    raw_theme = raw.get("theme") if isinstance(raw.get("theme"), dict) else {}
    theme = {**fallback["theme"], **{k: str(v) for k, v in raw_theme.items() if v is not None}}
    if colors:
        for k, v in colors.items():
            if v:
                theme[k] = v
    if effects:
        for k, v in effects.items():
            if v:
                theme[k] = v

    raw_blocks = raw.get("blocks") if isinstance(raw.get("blocks"), list) else []
    blocks: list[dict[str, Any]] = []
    for idx, blk in enumerate(raw_blocks):
        if not isinstance(blk, dict):
            continue
        b_type = str(blk.get("type") or "features")
        b_id = str(blk.get("id") or f"blk_{idx}_{uuid.uuid4().hex[:6]}")
        b_data = blk.get("data") if isinstance(blk.get("data"), dict) else {}
        if b_type == "section" and not b_data.get("html") and blk.get("html"):
            b_data = {**b_data, "html": str(blk["html"])}
        blocks.append({"id": b_id, "type": b_type, "data": b_data})

    if not blocks:
        blocks = fallback["blocks"]

    blocks = validate_site_blocks(blocks, prompt=fallback_prompt, niche=niche)
    return {"title": title, "theme": theme, "blocks": blocks}


async def _call_gemini(system_prompt: str, user_prompt: str, expect_xml: bool = True) -> dict[str, Any]:
    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{settings.gemini_model}:generateContent?key={settings.gemini_api_key}"
    )
    gen_cfg: dict[str, Any] = {"temperature": 0.7}
    if not expect_xml:
        gen_cfg["responseMimeType"] = "application/json"
    payload = {
        "contents": [{"role": "user", "parts": [{"text": f"{system_prompt}\n\nЗапрос:\n{user_prompt}"}]}],
        "generationConfig": gen_cfg,
    }
    async with httpx.AsyncClient(timeout=60.0) as client:
        resp = await client.post(url, json=payload)
        resp.raise_for_status()
        data = resp.json()
    text = data["candidates"][0]["content"]["parts"][0]["text"]
    return _parse_xml_site_response(text) if expect_xml else _extract_json(text)


async def _call_openai_raw(
    system_prompt: str,
    user_prompt: str,
    model_name: str,
    json_mode: bool = False,
) -> str:
    base_url = settings.openai_base_url.rstrip("/")
    url = f"{base_url}/chat/completions"
    payload: dict[str, Any] = {
        "model": model_name,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.65,
        "max_tokens": 9000,
        "stream": True,
    }
    if "nemotron" in model_name.lower():
        payload["reasoning"] = {"effort": "low"}
    if json_mode and "api.openai.com" in base_url:
        payload["response_format"] = {"type": "json_object"}

    headers = {"Authorization": f"Bearer {settings.openai_api_key}"}
    chunks: list[str] = []
    async with httpx.AsyncClient(timeout=httpx.Timeout(120.0, connect=15.0)) as client:
        async with client.stream("POST", url, json=payload, headers=headers) as resp:
            resp.raise_for_status()
            async for line in resp.aiter_lines():
                if not line.startswith("data: "):
                    continue
                body = line[6:].strip()
                if not body or body == "[DONE]":
                    continue
                try:
                    evt = json.loads(body)
                except Exception:
                    continue
                delta = ((evt.get("choices") or [{}])[0]).get("delta") or {}
                txt = delta.get("content")
                if txt:
                    chunks.append(txt)
    return "".join(chunks)


SYSTEM_HTML_SITE_PROMPT = """Спроектируй уникальный, адаптивный (375px–1440px) коммерческий сайт на русском языке.

ВОЗВРАЩАЙ ОТВЕТ СТРОГО В ФОРМАТЕ XML-БЛОКОВ (без markdown-обёрток ```):
<title>Название сайта</title>
<theme>{"primaryColor":"#hex","bgColor":"#hex","surfaceColor":"#hex","textColor":"#hex","mutedColor":"#hex","borderColor":"rgba(...)","fontDisplay":"Cormorant Garamond","fontBody":"Inter","fontMono":"JetBrains Mono","borderRadius":"12px","heroEffect":"none","cardEffect":"spotlight","buttonEffect":"specular","designStyle":"editorial-light"}</theme>
<block id="b1_header" category="header" name="Шапка">
  <header class="sticky top-0 z-40 border-b border-[var(--border)] bg-[var(--bg)]/90 backdrop-blur-md">...</header>
</block>
<block id="b2_hero" category="hero" name="Первый экран">
  <section class="relative overflow-hidden mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-20">...</section>
</block>
<block id="b3_showcase" category="features" name="Витрина или направления">
  <section ...>...</section>
</block>
<block id="b4_interactive" category="pricing" name="Меню / Программы / Тарифы с интерактивом">
  <section ...>...<script>...</script></section>
</block>
<block id="b5_trust" category="faq" name="Детали / Вопросы или Отзывы">
  <section ...>...</section>
</block>
<block id="b6_footer" category="footer" name="Заявка, контакты и подвал">
  <div id="sf-contact">...<footer>...</footer></div>
</block>

КРИТИЧЕСКИЕ ПРАВИЛА:
1. Создай ровно 6 самостоятельных блоков (`b1`..`b6`). Каждый блок должен быть полностью самодостаточным HTML-фрагментом на Tailwind CSS.
2. В классах Tailwind используй токены темы: `bg-[var(--bg)]`, `bg-[var(--surface)]`, `text-[var(--text)]`, `text-[var(--muted)]`, `bg-[var(--primary)]`, `text-[var(--on-primary)]`, `border-[var(--border)]`, `rounded-[var(--radius)]`, `font-display`, `font-mono`.
3. Всегда делай mobile-first сетки: `grid-cols-1 md:grid-cols-12` или `md:grid-cols-2`, прячь длинное меню в `<header>` под `hidden md:flex` и добавляй кнопку `data-sf-menu-btn="mob-nav"` + `<div id="mob-nav" class="hidden md:hidden ...">`.
4. Используй ТОЛЬКО реальные URL фотографий из списка ниже (не придумывай чужие URL Unsplash!). В 6-м блоке обязательно сделай рабочий `<form>` с `onsubmit="event.preventDefault(); ..."` и аккуратный `<footer>`.
5. Следуй переданной `ДИЗАЙН-КОНЦЕПЦИИ ПРОЕКТА` и не пиши шаблонные слоп-фразы."""


async def generate_site_with_ai(
    prompt: str,
    niche: str | None = None,
    style: str | None = None,
    brand_name: str | None = None,
    colors: dict[str, str] | None = None,
    effects: dict[str, str] | None = None,
    sections: list[str] | None = None,
    model: str | None = None,
) -> tuple[dict[str, Any], str]:
    provider = settings.ai_provider.lower()
    direction = draw_design_direction(prompt, niche=niche, style=style, colors=colors)
    photos = await fetch_photos_for_prompt(
        prompt, niche=niche, limit=5, allow_network=(provider != "demo")
    )

    skill_text = load_design_skill()
    lib_summary = load_library_summary()
    system_prompt = f"{SYSTEM_HTML_SITE_PROMPT}\n\n{skill_text}\n\n{lib_summary}".strip()

    photo_lines = "\n".join(f"- {p['url']}  ({p['alt']})" for p in photos)
    user_parts = [
        direction["rendered"],
        f"\nПРОВЕРЕННЫЕ ФОТОГРАФИИ ПО НИШЕ (используй только их):\n{photo_lines}",
        f"\nЗапрос пользователя: {prompt}",
    ]
    if brand_name:
        user_parts.append(f"Точное название бренда: {brand_name}")
    if niche:
        user_parts.append(f"Ниша бизнеса: {niche}")
    if style:
        user_parts.append(f"Тон темы: {style}")
    if colors:
        user_parts.append(f"Точные цвета пользователя (обязательно сохрани в <theme>): {json.dumps(colors, ensure_ascii=False)}")
    if effects:
        user_parts.append(f"Эффекты Vue Bits (учти атрибуты data-sf-hero-canvas / data-sf-spotlight / data-sf-shader / data-sf-specular): {json.dumps(effects, ensure_ascii=False)}")
    if sections:
        user_parts.append(f"Акцент на блоках: {', '.join(sections)}")
    full_prompt = "\n".join(user_parts)

    if provider in ("auto", "gemini") and settings.gemini_api_key:
        try:
            result = await _call_gemini(system_prompt, full_prompt, expect_xml=True)
            return (
                _normalize_site_payload(result, prompt, niche, style, brand_name, colors, effects),
                "gemini",
            )
        except Exception:
            if provider == "gemini":
                raise

    if provider in ("auto", "openai") and settings.openai_api_key:
        requested_model = (model or "").strip() or settings.openai_model
        candidate_models = [requested_model]
        if provider == "auto" and "anymodel.org" in settings.openai_base_url and requested_model != "gc/gemini-2.5-flash":
            candidate_models.append("gc/gemini-2.5-flash")

        for candidate in candidate_models:
            try:
                raw_text = await _call_openai_raw(system_prompt, full_prompt, candidate, json_mode=False)
                parsed = _parse_xml_site_response(raw_text)
                return (
                    _normalize_site_payload(parsed, prompt, niche, style, brand_name, colors, effects),
                    candidate,
                )
            except Exception:
                if provider == "openai":
                    raise
                continue

    demo_res = build_demo_studio_site(
        prompt, niche=niche, style=style, brand_name=brand_name, colors=colors
    )
    return (
        _normalize_site_payload(demo_res, prompt, niche, style, brand_name, colors, effects),
        "demo",
    )


async def rewrite_block_with_ai(
    block_type: str,
    instruction: str,
    current_data: dict[str, Any],
    model: str | None = None,
) -> tuple[dict[str, Any], str]:
    is_html_section = block_type == "section" and isinstance(current_data.get("html"), str)
    provider = settings.ai_provider.lower()

    if is_html_section:
        system_prompt = (
            "Ты — ведущий UI/Tailwind разработчик. Перепиши переданный HTML-блок согласно инструкции пользователя. "
            "Сохрани дизайн-токены Tailwind (`var(--bg)`, `var(--surface)`, `var(--text)`, `var(--muted)`, `var(--primary)`, `var(--border)`, `rounded-[var(--radius)]`, `font-display`), "
            "мобильную адаптивность и русский язык. Верни ТОЛЬКО обновлённый HTML фрагмент без markdown-обёрток ```."
        )
        user_prompt = (
            f"Категория секции: {current_data.get('category', 'section')}\n"
            f"Задача: {instruction}\n\n"
            f"Текущий HTML:\n{current_data['html']}"
        )
    else:
        system_prompt = (
            "Ты — ИИ-редактор сайтов. Измени JSON поля data блока согласно инструкции пользователя, "
            "сохраняя исходную структуру ключей. Верни только JSON объект вида {\"data\": {...}}."
        )
        user_prompt = f"Тип блока: {block_type}\nИнструкция: {instruction}\nТекущие данные: {json.dumps(current_data, ensure_ascii=False)}"

    if provider in ("auto", "gemini") and settings.gemini_api_key:
        try:
            if is_html_section:
                res = await _call_gemini(system_prompt, user_prompt, expect_xml=False)
                if isinstance(res, dict) and "html" in res:
                    return {**current_data, "html": str(res["html"])}, "gemini"
            else:
                res = await _call_gemini(system_prompt, user_prompt, expect_xml=False)
                return res.get("data", res), "gemini"
        except Exception:
            pass

    if provider in ("auto", "openai") and settings.openai_api_key:
        target_model = (model or "").strip() or (
            "gc/gemini-2.5-flash" if "anymodel.org" in settings.openai_base_url else settings.openai_model
        )
        try:
            raw_text = await _call_openai_raw(system_prompt, user_prompt, target_model, json_mode=not is_html_section)
            if is_html_section:
                cleaned = sanitize_section_html(_strip_think_and_fences(raw_text))
                if "<" in cleaned and ">" in cleaned:
                    return {**current_data, "html": cleaned}, target_model
            else:
                res = _extract_json(raw_text)
                return res.get("data", res), target_model
        except Exception:
            pass

    updated = dict(current_data)
    if is_html_section:
        note = html_lib.escape(instruction.strip())
        updated_html = re.sub(
            r"(<p\b[^>]*>)(.*?)(</p>)",
            lambda m: f"{m.group(1)}{m.group(2)} ({note}){m.group(3)}",
            updated["html"],
            count=1,
            flags=re.DOTALL,
        )
        updated["html"] = updated_html
    elif "title" in updated and isinstance(updated["title"], str):
        updated["title"] = f"{updated['title']} — {instruction.strip().capitalize()}"
    elif "subtitle" in updated and isinstance(updated["subtitle"], str):
        updated["subtitle"] = f"{updated['subtitle']} ({instruction.strip()})"
    return updated, "demo"
