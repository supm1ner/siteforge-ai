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
        brand = "Покровка 19"
        theme = {
            "primaryColor": "#c85a32",
            "bgColor": "#F6F0E4",
            "surfaceColor": "#FCF8F0",
            "textColor": "#231A15",
            "mutedColor": "#6b5b52",
            "fontFamily": "Georgia, serif",
            "borderRadius": "16px",
            "heroLayout": "split",
            "featuresLayout": "list",
            "designStyle": "editorial-light",
        }
        badge = "Спешелти кофе и пекарня"
        hero_title = "Свежая обжарка и слоёная выпечка к 8 утра"
        hero_sub = "Варим фильтр на зерне из Эфиопии и Колумбии. Выпекаем круассаны на фермерском масле каждые два часа."
        primary_cta = "Забронировать стол"
        secondary_cta = "Меню дня"
        highlight = "Скидка 15% на кофе в свою кружку весь день"
        hero_items = [
            {"label": "Фильтр Эфиопия", "value": "270 ₽"},
            {"label": "Миндальный круассан", "value": "310 ₽"},
            {"label": "Пряный раф", "value": "340 ₽"},
        ]
        features = [
            {"title": "Фильтр-кофе — 270 ₽", "description": "Эфиопия Гуджи: бергамот, персик и жасмин, 250 мл."},
            {"title": "Миндальный круассан — 310 ₽", "description": "Хрустящее слоёное тесто с миндальным франжипаном."},
            {"title": "Флэт уайт на овсяном — 310 ₽", "description": "Двойной эспрессо на бразильском зерне, 200 мл."},
        ]
        stats_items = [
            {"value": "08:00", "label": "Открытие каждое утро"},
            {"value": "18 сортов", "label": "Зерна в ротации"},
            {"value": "4.9 ★", "label": "Рейтинг на Картах"},
            {"value": "15 мин", "label": "Доставка по району"},
        ]
    elif any(k in p for k in ("паркур", "фриран", "фитнес", "йога", "спорт", "трениров", "зал")):
        brand = "URBAN JUMP"
        theme = {
            "primaryColor": "#b8f229",
            "bgColor": "#0A0A0C",
            "surfaceColor": "#141418",
            "textColor": "#F5F5F7",
            "mutedColor": "#9CA3AF",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "2px",
            "heroLayout": "editorial",
            "featuresLayout": "bento",
            "designStyle": "brutalist-grid",
        }
        badge = "Крытый зал 1 200 м² • Москва"
        hero_title = "Паркур и фриран с нуля до уверенных связок за 12 недель"
        hero_sub = "Поролоновая яма, бетонные и деревянные конструкции, маты и разбор техники с тренерами в группах до 10 человек."
        primary_cta = "Записаться на пробное"
        secondary_cta = "Расписание групп"
        highlight = "Первая тренировка и страховка — 900 ₽"
        hero_items = [
            {"label": "Вт / Чт 19:00", "value": "База"},
            {"label": "Ср / Пт 20:00", "value": "Акробатика"},
            {"label": "Сб 14:00", "value": "Открытый зал"},
        ]
        features = [
            {"title": "Безопасный старт", "description": "Прыжковые подушки, мягкие маты и подводящие упражнения без риска травм."},
            {"title": "Малые группы до 10 человек", "description": "Тренер ставит технику каждому ученику и страхует на элементах."},
            {"title": "Свободный доступ в зал", "description": "Приходите отрабатывать связки самостоятельно по выходным."},
        ]
        stats_items = [
            {"value": "1 200 м²", "label": "Площадь зала"},
            {"value": "8", "label": "Тренеров-практиков"},
            {"value": "до 10", "label": "Человек в группе"},
            {"value": "7 дней", "label": "Работаем без выходных"},
        ]
    elif any(k in p for k in ("стоматолог", "клиник", "врач", "медиц", "красот", "салон")):
        brand = "Estetica Clinic"
        theme = {
            "primaryColor": "#0ea5e9",
            "bgColor": "#F8FAFC",
            "surfaceColor": "#FFFFFF",
            "textColor": "#0F172A",
            "mutedColor": "#475569",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "20px",
            "heroLayout": "split",
            "featuresLayout": "cards",
            "designStyle": "editorial-light",
        }
        badge = "Бережная стоматология"
        hero_title = "Точная диагностика и лечение без боли с первого визита"
        hero_sub = "3D-снимок, план лечения с фиксированной сметой до начала процедур и внимательные врачи со стажем от 10 лет."
        primary_cta = "Записаться на приём"
        secondary_cta = "Прайс-лист"
        highlight = "Бесплатная первичная консультация и КТ-разбор"
        hero_items = [
            {"label": "Гигиена AirFlow", "value": "5 500 ₽"},
            {"label": "Лечение кариеса", "value": "от 6 900 ₽"},
            {"label": "3D-диагностика", "value": "0 ₽"},
        ]
        features = [
            {"title": "Врачи со стажем 10+ лет", "description": "Терапевты, ортопеды и хирурги работают в одной команде."},
            {"title": "Лечение под микроскопом", "description": "Сохраняем живые ткани зуба с точностью до долей миллиметра."},
            {"title": "Фиксированная смета", "description": "Итоговая цена согласуется до лечения и не растёт в процессе."},
        ]
        stats_items = [
            {"value": "12 лет", "label": "Работаем в Москве"},
            {"value": "4.95 ★", "label": "На ПроДокторов"},
            {"value": "30 мин", "label": "Готовность 3D-плана"},
            {"value": "5 лет", "label": "Гарантия на пломбы"},
        ]
    elif any(k in p for k in ("архитектур", "дизайн", "интерьер", "ремонт", "бюро")):
        brand = "ФОРМА БЮРО"
        theme = {
            "primaryColor": "#1D4ED8",
            "bgColor": "#EAE7DF",
            "surfaceColor": "#F5F3EE",
            "textColor": "#141413",
            "mutedColor": "#57534E",
            "fontFamily": "Georgia, serif",
            "borderRadius": "0px",
            "heroLayout": "editorial",
            "featuresLayout": "list",
            "designStyle": "brutalist-grid",
        }
        badge = "Архитектура и интерьеры"
        hero_title = "Частные дома и общественные пространства под ключ"
        hero_sub = "Берём на себя всё: геологию, архитектурный проект, рабочие чертежи, комплектацию и авторский надзор."
        primary_cta = "Обсудить объект"
        secondary_cta = "Портфолио"
        highlight = "47 реализованных объектов в Москве и области"
        hero_items = [
            {"label": "Дом в Переделкино", "value": "340 м²"},
            {"label": "Офис на Яузе", "value": "620 м²"},
            {"label": "Павильон у воды", "value": "95 м²"},
        ]
        features = [
            {"title": "Архитектурный проект", "description": "Посадка на рельеф, 3D-визуализация и конструктивные узлы."},
            {"title": "Рабочая документация", "description": "Детальные чертежи для строителей и инженерия без догадок."},
            {"title": "Авторский надзор", "description": "Еженедельные выезды на стройку и контроль сметы."},
        ]
        stats_items = [
            {"value": "47", "label": "Сданных объектов"},
            {"value": "11 лет", "label": "Практики бюро"},
            {"value": "0 ₽", "label": "Выезд на участок"},
            {"value": "12 мес", "label": "Средний цикл стройки"},
        ]
    else:
        clean_words = [w for w in re.findall(r"[А-Яа-яA-Za-z0-9]+", prompt) if len(w) > 3]
        brand = clean_words[0].capitalize() if clean_words else "NovaProject"
        is_light = style == "light"
        theme = {
            "primaryColor": "#6366f1",
            "bgColor": "#f8fafc" if is_light else "#07090F",
            "surfaceColor": "#ffffff" if is_light else "#111624",
            "textColor": "#0f172a" if is_light else "#f8fafc",
            "mutedColor": "#475569" if is_light else "#94a3b8",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "16px",
            "heroLayout": "split" if is_light else "centered",
            "featuresLayout": "bento",
            "designStyle": "editorial-light" if is_light else "glass-dark",
        }
        badge = "Готовое решение под ключ"
        hero_title = f"{brand}: понятный сервис для ваших клиентов"
        short_desc = prompt.strip()[:120]
        hero_sub = f"Направление: {short_desc}. Прозрачные условия, быстрая связь и запуск в короткие сроки."
        primary_cta = "Начать сейчас"
        secondary_cta = "Узнать подробнее"
        highlight = "Первая консультация и расчёт бесплатно"
        hero_items = [
            {"label": "Запуск", "value": "от 3 дней"},
            {"label": "Поддержка", "value": "24/7"},
            {"label": "Договор", "value": "Фикс цена"},
        ]
        features = [
            {"title": "Быстрый старт", "description": "Запускаем проект в кратчайшие сроки с понятным результатом."},
            {"title": "Индивидуальный подход", "description": "Адаптируем решение под специфику вашей ниши."},
            {"title": "Прозрачная смета", "description": "Фиксируем стоимость и сроки до начала работы."},
        ]
        stats_items = [
            {"value": "3 дня", "label": "Средний запуск"},
            {"value": "98%", "label": "Соблюдение сроков"},
            {"value": "24/7", "label": "Связь с командой"},
            {"value": "100%", "label": "Фиксированная смета"},
        ]

    return {
        "title": f"{brand} — официальный сайт",
        "theme": theme,
        "blocks": [
            {
                "id": f"blk_{uuid.uuid4().hex[:8]}",
                "type": "header",
                "data": {"brand": brand, "links": ["Преимущества", "Тарифы", "Вопросы", "Контакты"], "ctaText": primary_cta},
            },
            {
                "id": f"blk_{uuid.uuid4().hex[:8]}",
                "type": "hero",
                "data": {
                    "badge": badge,
                    "title": hero_title,
                    "subtitle": hero_sub,
                    "primaryCta": primary_cta,
                    "secondaryCta": secondary_cta,
                    "highlight": highlight,
                    "items": hero_items,
                },
            },
            {
                "id": f"blk_{uuid.uuid4().hex[:8]}",
                "type": "stats",
                "data": {"title": "Ключевые факты", "items": stats_items},
            },
            {
                "id": f"blk_{uuid.uuid4().hex[:8]}",
                "type": "features",
                "data": {
                    "title": "Что вы получаете",
                    "subtitle": "Конкретные детали без лишних обещаний",
                    "items": features,
                },
            },
            {
                "id": f"blk_{uuid.uuid4().hex[:8]}",
                "type": "pricing",
                "data": {
                    "title": "Тарифы и форматы",
                    "subtitle": "Оплата картой или по СБП",
                    "items": [
                        {"name": "Базовый", "price": "3 900 ₽", "period": "/ мес", "popular": False, "features": ["Базовый доступ", "Поддержка в чате", "Быстрый старт"], "cta": "Выбрать"},
                        {"name": "Оптимальный", "price": "7 900 ₽", "period": "/ мес", "popular": True, "features": ["Полный набор", "Приоритетный ответ", "Персональный куратор"], "cta": "Подключить"},
                        {"name": "Про", "price": "14 900 ₽", "period": "/ мес", "popular": False, "features": ["Максимум опций", "Индивидуальная настройка", "Гарантия SLA"], "cta": "Обсудить"},
                    ],
                },
            },
            {
                "id": f"blk_{uuid.uuid4().hex[:8]}",
                "type": "contact",
                "data": {
                    "title": "Связаться с нами",
                    "subtitle": "Отвечаем в течение 15 минут в рабочее время",
                    "email": "hello@example.ru",
                    "phone": "+7 (999) 240-18-90",
                    "address": "Москва, центр",
                    "buttonText": "Отправить заявку",
                },
            },
            {
                "id": f"blk_{uuid.uuid4().hex[:8]}",
                "type": "footer",
                "data": {"brand": brand, "copyright": f"© 2026 {brand}.", "links": ["Политика", "Оферта", "Telegram"]},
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
