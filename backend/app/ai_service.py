import json
import re
import uuid
from pathlib import Path
from typing import Any

import httpx

from .config import settings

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


def _extract_json(text: str) -> dict[str, Any]:
    cleaned = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()
    fence = re.search(r"```(?:json)?\s*(\{.*\})\s*```", cleaned, re.DOTALL)
    if fence:
        cleaned = fence.group(1)
    else:
        brace = re.search(r"(\{.*\})", cleaned, re.DOTALL)
        if brace:
            cleaned = brace.group(1)
    return json.loads(cleaned)


async def _call_gemini(system_prompt: str, user_prompt: str) -> dict[str, Any]:
    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{settings.gemini_model}:generateContent?key={settings.gemini_api_key}"
    )
    payload = {
        "contents": [{"role": "user", "parts": [{"text": f"{system_prompt}\n\nЗапрос пользователя:\n{user_prompt}"}]}],
        "generationConfig": {"responseMimeType": "application/json", "temperature": 0.7},
    }
    async with httpx.AsyncClient(timeout=45.0) as client:
        resp = await client.post(url, json=payload)
        resp.raise_for_status()
        data = resp.json()
    text = data["candidates"][0]["content"]["parts"][0]["text"]
    return _extract_json(text)


def _normalize_site_payload(
    raw: dict[str, Any],
    fallback_prompt: str,
    style: str | None = None,
    colors: dict[str, str] | None = None,
    effects: dict[str, str] | None = None,
) -> dict[str, Any]:
    fallback = _smart_demo_site(fallback_prompt, style)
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
        blocks.append({"id": b_id, "type": b_type, "data": b_data})

    if not blocks:
        blocks = fallback["blocks"]

    return {"title": title, "theme": theme, "blocks": blocks}


async def _call_openai(system_prompt: str, user_prompt: str) -> dict[str, Any]:
    base_url = settings.openai_base_url.rstrip("/")
    url = f"{base_url}/chat/completions"
    payload: dict[str, Any] = {
        "model": settings.openai_model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.7,
    }
    if "api.openai.com" in base_url:
        payload["response_format"] = {"type": "json_object"}
    headers = {"Authorization": f"Bearer {settings.openai_api_key}"}
    async with httpx.AsyncClient(timeout=120.0) as client:
        resp = await client.post(url, json=payload, headers=headers)
        resp.raise_for_status()
        data = resp.json()
    text = data["choices"][0]["message"]["content"]
    return _extract_json(text)


def _normalize_site_payload(
    raw: dict[str, Any],
    fallback_prompt: str,
    style: str | None = None,
    colors: dict[str, str] | None = None,
    effects: dict[str, str] | None = None,
) -> dict[str, Any]:
    fallback = _smart_demo_site(fallback_prompt, style)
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
        blocks.append({"id": b_id, "type": b_type, "data": b_data})

    if not blocks:
        blocks = fallback["blocks"]

    return {"title": title, "theme": theme, "blocks": blocks}


def _smart_demo_site(prompt: str, style: str | None = None) -> dict[str, Any]:
    p = prompt.lower()

    if any(k in p for k in ("кофе", "кафе", "пекар", "ресторан", "пицц", "кондитер")):
        brand = "Roast & Bloom"
        theme = {
            "primaryColor": "#d97706",
            "bgColor": "#1c1917",
            "surfaceColor": "#292524",
            "textColor": "#fafaf9",
            "mutedColor": "#a8a29e",
            "fontFamily": "Georgia, serif",
            "borderRadius": "18px",
            "heroLayout": "split",
            "featuresLayout": "list",
        }
        badge = "Авторская кухня и спешелти кофе"
        hero_title = "Вкус, ради которого хочется замедлиться"
        features = [
            {"title": "Свежая обжарка", "description": "Зерно от локальных обжарщиков каждую неделю."},
            {"title": "Выпечка с утра", "description": "Тёплые круассаны и десерты собственного производства."},
            {"title": "Уютная атмосфера", "description": "Быстрый Wi-Fi, розетки и тихая зона для работы."},
        ]
    elif any(k in p for k in ("фитнес", "йога", "спорт", "трениров", "зал")):
        brand = "APEX GYM"
        theme = {
            "primaryColor": "#84cc16",
            "bgColor": "#0a0a0a",
            "surfaceColor": "#171717",
            "textColor": "#fafafa",
            "mutedColor": "#a3a3a3",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "12px",
            "heroLayout": "editorial",
            "featuresLayout": "bento",
        }
        badge = "Персональный прогресс каждый день"
        hero_title = "Сильное тело и энергия без изнурительных диет"
        features = [
            {"title": "Опытные тренеры", "description": "Индивидуальная программа под ваши цели и здоровье."},
            {"title": "Современный зал", "description": "Новые тренажёры и просторные залы для групповых занятий."},
            {"title": "Гибкий график", "description": "Работаем с 07:00 до 23:00 без выходных."},
        ]
    elif any(k in p for k in ("стоматолог", "клиник", "врач", "медиц", "красот", "салон")):
        brand = "Estetica Clinic"
        theme = {
            "primaryColor": "#0ea5e9",
            "bgColor": "#f8fafc",
            "surfaceColor": "#ffffff",
            "textColor": "#0f172a",
            "mutedColor": "#475569",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "20px",
            "heroLayout": "split",
            "featuresLayout": "cards",
        }
        badge = "Забота о здоровье и комфорте"
        hero_title = "Бережный подход и точная диагностика с первого визита"
        features = [
            {"title": "Врачи высшей категории", "description": "Средний стаж специалистов — более 10 лет."},
            {"title": "Без боли и стресса", "description": "Современное оборудование и деликатная анестезия."},
            {"title": "Прозрачный план", "description": "Фиксируем стоимость лечения до начала процедур."},
        ]
    else:
        clean_words = [w for w in re.findall(r"[А-Яа-яA-Za-z0-9]+", prompt) if len(w) > 3]
        brand = clean_words[0].capitalize() if clean_words else "NovaProject"
        is_light = style == "light"
        theme = {
            "primaryColor": "#6366f1",
            "bgColor": "#f8fafc" if is_light else "#090d16",
            "surfaceColor": "#ffffff" if is_light else "#111827",
            "textColor": "#0f172a" if is_light else "#f8fafc",
            "mutedColor": "#475569" if is_light else "#94a3b8",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "16px",
            "heroLayout": "centered",
            "featuresLayout": "bento",
        }
        badge = "Под ключ за несколько дней"
        hero_title = f"{brand}: понятный сервис для ваших клиентов"
        features = [
            {"title": "Быстрый старт", "description": "Запускаем проект в кратчайшие сроки с понятным результатом."},
            {"title": "Индивидуальный подход", "description": "Адаптируем решение под специфику вашей ниши."},
            {"title": "Поддержка 24/7", "description": "Всегда на связи и готовы помочь с развитием."},
        ]

    short_desc = prompt.strip()
    if len(short_desc) > 140:
        short_desc = short_desc[:137] + "..."

    return {
        "title": f"{brand} — официальный сайт",
        "theme": theme,
        "blocks": [
            {
                "id": f"blk_{uuid.uuid4().hex[:8]}",
                "type": "header",
                "data": {"brand": brand, "links": ["Преимущества", "Тарифы", "Отзывы", "Контакты"], "ctaText": "Оставить заявку"},
            },
            {
                "id": f"blk_{uuid.uuid4().hex[:8]}",
                "type": "hero",
                "data": {
                    "badge": badge,
                    "title": hero_title,
                    "subtitle": f"Направление: {short_desc}. Понятные условия, быстрая связь и прозрачный расчёт стоимости.",
                    "primaryCta": "Начать сейчас",
                    "secondaryCta": "Узнать подробнее",
                    "highlight": "Первая консультация бесплатно",
                },
            },
            {
                "id": f"blk_{uuid.uuid4().hex[:8]}",
                "type": "stats",
                "data": {
                    "title": "Ключевые показатели",
                    "items": [
                        {"value": "5+ лет", "label": "Опыта в нише"},
                        {"value": "500+", "label": "Довольных клиентов"},
                        {"value": "99%", "label": "Положительных отзывов"},
                        {"value": "15 мин", "label": "Среднее время ответа"},
                    ],
                },
            },
            {
                "id": f"blk_{uuid.uuid4().hex[:8]}",
                "type": "features",
                "data": {
                    "title": "Почему выбирают нас",
                    "subtitle": "Главные преимущества нашего предложения",
                    "items": features,
                },
            },
            {
                "id": f"blk_{uuid.uuid4().hex[:8]}",
                "type": "pricing",
                "data": {
                    "title": "Тарифы и пакеты",
                    "subtitle": "Выберите оптимальный вариант",
                    "items": [
                        {"name": "Старт", "price": "3 900 ₽", "period": "/ мес", "popular": False, "features": ["Базовый пакет", "Поддержка в чате", "Быстрый запуск"], "cta": "Выбрать"},
                        {"name": "Оптимальный", "price": "7 900 ₽", "period": "/ мес", "popular": True, "features": ["Полный функционал", "Приоритетная поддержка", "Персональный куратор"], "cta": "Подключить"},
                        {"name": "Премиум", "price": "15 900 ₽", "period": "/ мес", "popular": False, "features": ["Максимум возможностей", "Индивидуальная настройка", "Гарантия SLA"], "cta": "Обсудить"},
                    ],
                },
            },
            {
                "id": f"blk_{uuid.uuid4().hex[:8]}",
                "type": "contact",
                "data": {
                    "title": "Связаться с нами",
                    "subtitle": "Оставьте контакты — мы перезвоним в течение 15 минут",
                    "email": "info@example.ru",
                    "phone": "+7 (999) 000-11-22",
                    "address": "Москва, центр",
                    "buttonText": "Отправить заявку",
                },
            },
            {
                "id": f"blk_{uuid.uuid4().hex[:8]}",
                "type": "footer",
                "data": {"brand": brand, "copyright": f"© 2026 {brand}. Все права защищены.", "links": ["Политика", "Оферта", "Telegram"]},
            },
        ],
    }


SYSTEM_SITE_PROMPT = """Ты — профессиональный веб-дизайнер и копирайтер. Сгенерируй структуру лендинга на русском языке в формате строгого JSON.
Верни JSON со следующими полями:
{
  "title": "Название сайта",
  "theme": {
    "primaryColor": "#6366f1",
    "bgColor": "#090d16",
    "surfaceColor": "#111827",
    "textColor": "#f8fafc",
    "mutedColor": "#94a3b8",
    "fontFamily": "Inter, system-ui, sans-serif",
    "borderRadius": "16px",
    "heroLayout": "centered",
    "featuresLayout": "bento"
  },
  "blocks": [
    {"id": "b1", "type": "header", "data": {"brand": "...", "links": ["..."], "ctaText": "..."}},
    {"id": "b2", "type": "hero", "data": {"badge": "...", "title": "...", "subtitle": "...", "primaryCta": "...", "secondaryCta": "...", "highlight": "..."}},
    {"id": "b3", "type": "stats", "data": {"title": "...", "items": [{"value": "...", "label": "..."}]}},
    {"id": "b4", "type": "features", "data": {"title": "...", "subtitle": "...", "items": [{"title": "...", "description": "..."}]}},
    {"id": "b5", "type": "pricing", "data": {"title": "...", "subtitle": "...", "items": [{"name": "...", "price": "...", "period": "/ мес", "popular": true, "features": ["..."], "cta": "..."}]}},
    {"id": "b6", "type": "contact", "data": {"title": "...", "subtitle": "...", "email": "...", "phone": "...", "address": "...", "buttonText": "..."}},
    {"id": "b7", "type": "footer", "data": {"brand": "...", "copyright": "...", "links": ["..."]}}
  ]
}
Все тексты должны быть живыми, продающими и соответствовать нише из запроса пользователя."""


async def generate_site_with_ai(
    prompt: str,
    niche: str | None = None,
    style: str | None = None,
    brand_name: str | None = None,
    colors: dict[str, str] | None = None,
    effects: dict[str, str] | None = None,
    sections: list[str] | None = None,
) -> tuple[dict[str, Any], str]:
    provider = settings.ai_provider.lower()
    skill_text = load_design_skill()
    lib_summary = load_library_summary()
    system_prompt = f"{SYSTEM_SITE_PROMPT}\n\n{skill_text}\n\n{lib_summary}".strip()

    parts = [prompt]
    if brand_name:
        parts.append(f"Название бренда: {brand_name}")
    if niche:
        parts.append(f"Ниша: {niche}")
    if style:
        parts.append(f"Тема: {style}")
    if colors:
        parts.append(f"Палитра (использовать точно): {json.dumps(colors, ensure_ascii=False)}")
    if effects:
        parts.append(f"Эффекты Vue Bits: {json.dumps(effects, ensure_ascii=False)}")
    if sections:
        parts.append(f"Обязательные блоки: {', '.join(sections)}")
    full_prompt = "\n".join(parts)

    if provider in ("auto", "gemini") and settings.gemini_api_key:
        try:
            result = await _call_gemini(system_prompt, full_prompt)
            return _normalize_site_payload(result, prompt, style, colors, effects), "gemini"
        except Exception:
            if provider == "gemini":
                raise

    if provider in ("auto", "openai") and settings.openai_api_key:
        try:
            result = await _call_openai(system_prompt, full_prompt)
            return _normalize_site_payload(result, prompt, style, colors, effects), "openai"
        except Exception:
            if provider == "openai":
                raise

    demo_res = _smart_demo_site(prompt, style)
    return _normalize_site_payload(demo_res, prompt, style, colors, effects), "demo"


async def rewrite_block_with_ai(block_type: str, instruction: str, current_data: dict[str, Any]) -> tuple[dict[str, Any], str]:
    system_prompt = (
        "Ты — ИИ-редактор сайтов. Измени JSON поля data блока согласно инструкции пользователя, "
        "сохраняя исходную структуру ключей. Верни только JSON объект вида {\"data\": {...}}."
    )
    user_prompt = f"Тип блока: {block_type}\nИнструкция: {instruction}\nТекущие данные: {json.dumps(current_data, ensure_ascii=False)}"

    provider = settings.ai_provider.lower()
    if provider in ("auto", "gemini") and settings.gemini_api_key:
        try:
            res = await _call_gemini(system_prompt, user_prompt)
            return res.get("data", res), "gemini"
        except Exception:
            pass
    if provider in ("auto", "openai") and settings.openai_api_key:
        try:
            res = await _call_openai(system_prompt, user_prompt)
            return res.get("data", res), "openai"
        except Exception:
            pass

    updated = dict(current_data)
    if "title" in updated and isinstance(updated["title"], str):
        updated["title"] = f"{updated['title']} — {instruction.strip().capitalize()}"
    elif "subtitle" in updated and isinstance(updated["subtitle"], str):
        updated["subtitle"] = f"{updated['subtitle']} ({instruction.strip()})"
    return updated, "demo"
