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
            "primaryColor": "#b45309",
            "bgColor": "#F6F0E4",
            "surfaceColor": "#FCF8F0",
            "textColor": "#231A15",
            "mutedColor": "#6b5b52",
            "fontFamily": "Georgia, serif",
            "borderRadius": "14px",
            "heroLayout": "split",
            "featuresLayout": "list",
            "designStyle": "editorial-light",
        }
        blocks = [
            {"id": "b1", "type": "header", "data": {"brand": brand, "links": ["Меню", "Отзывы", "Адрес"], "ctaText": "Забронировать стол"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Спешелти кофе и пекарня • 08:00–22:00",
                    "title": "Свежая обжарка и слоёная выпечка к 8 утра",
                    "subtitle": "Варим фильтр на зерне из Эфиопии и Колумбии. Выпекаем круассаны на фермерском масле каждые два часа.",
                    "primaryCta": "Забронировать стол",
                    "secondaryCta": "Смотреть меню",
                    "highlight": "Москва, Покровка, 19",
                    "image": "https://images.unsplash.com/photo-1509042239860-f550ce710b93?auto=format&fit=crop&w=1000&q=80",
                    "items": [
                        {"label": "Фильтр Эфиопия", "value": "270 ₽"},
                        {"label": "Миндальный круассан", "value": "310 ₽"},
                        {"label": "Пряный раф", "value": "340 ₽"},
                    ],
                },
            },
            {
                "id": "b3",
                "type": "gallery",
                "data": {
                    "title": "Позиции дня",
                    "subtitle": "Готовим с раннего утра из свежих продуктов",
                    "items": [
                        {"title": "Фильтр Эфиопия Гуджи", "tag": "270 ₽", "description": "Ноты бергамота, персика и жасмина.", "image": "https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?auto=format&fit=crop&w=800&q=80"},
                        {"title": "Миндальный круассан", "tag": "310 ₽", "description": "Слоёное тесто на сливочном масле с франжипаном.", "image": "https://images.unsplash.com/photo-1555507036-ab1f4038808a?auto=format&fit=crop&w=800&q=80"},
                        {"title": "Завтрак с лососем", "tag": "590 ₽", "description": "Бриошь, яйцо пашот, авокадо и зелень.", "image": "https://images.unsplash.com/photo-1525351484163-7529414344d8?auto=format&fit=crop&w=800&q=80"},
                    ],
                },
            },
            {
                "id": "b4",
                "type": "testimonials",
                "data": {
                    "title": "Гости о нас",
                    "items": [
                        {"author": "Мария К.", "role": "Постоянный гость", "text": "Лучший утренний фильтр на Покровке и тихий второй этаж для работы."},
                        {"author": "Артём В.", "role": "Дизайнер", "text": "Забегаю за миндальным круассаном перед работой уже второй год."},
                    ],
                },
            },
            {
                "id": "b5",
                "type": "contact",
                "data": {"title": "Ждём вас в гости", "subtitle": "Ежедневно с 08:00 до 22:00", "email": "hi@pokrovka19.ru", "phone": "+7 (495) 621-19-08", "address": "Москва, ул. Покровка, 19", "buttonText": "Забронировать столик"},
            },
            {"id": "b6", "type": "footer", "data": {"brand": brand, "copyright": "© 2026 Покровка 19.", "links": ["Меню", "Доставка", "Telegram"]}},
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
            "borderRadius": "4px",
            "heroLayout": "editorial",
            "featuresLayout": "bento",
            "designStyle": "brutalist-grid",
        }
        blocks = [
            {"id": "b1", "type": "header", "data": {"brand": brand, "links": ["Зоны", "Группы", "Цены", "Запись"], "ctaText": "Пробное занятие"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Крытый зал 1 200 м² • Москва",
                    "title": "Паркур и фриран с нуля до уверенных связок",
                    "subtitle": "Поролоновая яма, бетонные и деревянные конструкции, маты и разбор техники с тренерами в группах до 10 человек.",
                    "primaryCta": "Записаться на пробное — 900 ₽",
                    "secondaryCta": "Расписание",
                    "highlight": "Первая тренировка со страховкой",
                    "image": "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?auto=format&fit=crop&w=1400&q=80",
                },
            },
            {
                "id": "b3",
                "type": "gallery",
                "data": {
                    "title": "Зоны зала",
                    "subtitle": "Снаряды для базовой техники, акробатики и сложных связок",
                    "items": [
                        {"title": "Паркур-парк", "tag": "350 м²", "description": "Туры, перила и разноуровневые стенки для отработки прыжков.", "image": "https://images.unsplash.com/photo-1517836357463-d25dfeac3438?auto=format&fit=crop&w=800&q=80"},
                        {"title": "Батуты и яма", "tag": "Безопасно", "description": "Изучение сальто и координации в воздухе с мягким приземлением.", "image": "https://images.unsplash.com/photo-1571019614242-c5c5dee9f50b?auto=format&fit=crop&w=800&q=80"},
                        {"title": "Зона ОФП", "tag": "Сила и баланс", "description": "Турники, кольца и растяжка для профилактики травм.", "image": "https://images.unsplash.com/photo-1581009146145-b5ef050c2e1e?auto=format&fit=crop&w=800&q=80"},
                    ],
                },
            },
            {
                "id": "b4",
                "type": "pricing",
                "data": {
                    "title": "Абонементы",
                    "subtitle": "Можно приходить в группу или на открытый ковёр",
                    "items": [
                        {"name": "Разовое", "price": "900 ₽", "period": "/ визит", "popular": False, "features": ["Любая группа", "Аренда шкафчика", "Разбор с тренером"], "cta": "Записаться"},
                        {"name": "8 занятий", "price": "6 400 ₽", "period": "/ мес", "popular": True, "features": ["2 раза в неделю", "Заморозка 7 дней", "Открытый зал в Сб"], "cta": "Купить"},
                        {"name": "Безлимит", "price": "9 900 ₽", "period": "/ мес", "popular": False, "features": ["Все группы", "Свободный вход 7 дней", "2 персональные"], "cta": "Выбрать"},
                    ],
                },
            },
            {
                "id": "b5",
                "type": "contact",
                "data": {"title": "Запись на пробную тренировку", "subtitle": "Зал в 5 минутах от м. Электрозаводская", "email": "jump@urban.ru", "phone": "+7 (495) 902-14-88", "address": "Москва, ул. Большая Семёновская, 42", "buttonText": "Забронировать место"},
            },
            {"id": "b6", "type": "footer", "data": {"brand": brand, "copyright": "© 2026 URBAN JUMP.", "links": ["Расписание", "Тренеры", "Telegram"]}},
        ]
    elif any(k in p for k in ("стоматолог", "клиник", "врач", "медиц", "красот", "салон")):
        brand = "Estetica Clinic"
        theme = {
            "primaryColor": "#0284c7",
            "bgColor": "#F8FAFC",
            "surfaceColor": "#FFFFFF",
            "textColor": "#0F172A",
            "mutedColor": "#475569",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "18px",
            "heroLayout": "split",
            "featuresLayout": "cards",
            "designStyle": "editorial-light",
        }
        blocks = [
            {"id": "b1", "type": "header", "data": {"brand": brand, "links": ["Услуги", "Врачи", "Вопросы", "Контакты"], "ctaText": "Записаться"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Бережная стоматология",
                    "title": "Точная диагностика и лечение без боли с первого визита",
                    "subtitle": "3D-снимок, план лечения с фиксированной сметой до начала процедур и врачи со стажем от 10 лет.",
                    "primaryCta": "Записаться на приём",
                    "secondaryCta": "Прайс-лист",
                    "highlight": "Бесплатный КТ-разбор",
                    "image": "https://images.unsplash.com/photo-1629909613654-28e377c37b09?auto=format&fit=crop&w=1000&q=80",
                    "items": [
                        {"label": "Гигиена AirFlow", "value": "5 500 ₽"},
                        {"label": "Лечение кариеса", "value": "от 6 900 ₽"},
                        {"label": "3D-диагностика", "value": "0 ₽"},
                    ],
                },
            },
            {
                "id": "b3",
                "type": "features",
                "data": {
                    "title": "Как проходит приём",
                    "subtitle": "Без спешки и навязывания лишних процедур",
                    "items": [
                        {"title": "Врачи со стажем 10+ лет", "description": "Терапевты, ортопеды и хирурги работают в одной команде."},
                        {"title": "Лечение под микроскопом", "description": "Сохраняем живые ткани зуба с точностью до долей миллиметра."},
                        {"title": "Фиксированная смета", "description": "Итоговая цена согласуется до лечения и не меняется в процессе."},
                    ],
                },
            },
            {
                "id": "b4",
                "type": "faq",
                "data": {
                    "title": "Частые вопросы",
                    "items": [
                        {"q": "Больно ли лечить зубы?", "a": "Используем компьютерную анестезию и мягкую седацию, вы ничего не почувствуете."},
                        {"q": "Сколько действует гарантия?", "a": "Официальная гарантия по договору — до 5 лет на пломбы и коронки."},
                    ],
                },
            },
            {
                "id": "b5",
                "type": "contact",
                "data": {"title": "Запись на консультацию", "subtitle": "Подберём удобное окно на сегодня или завтра", "email": "care@estetica.ru", "phone": "+7 (495) 540-22-10", "address": "Москва, ул. Малая Бронная, 15", "buttonText": "Записаться"},
            },
            {"id": "b6", "type": "footer", "data": {"brand": brand, "copyright": "© 2026 Estetica Clinic.", "links": ["Лицензия", "Прайс", "Контакты"]}},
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
        blocks = [
            {"id": "b1", "type": "header", "data": {"brand": brand, "links": ["Проекты", "Этапы", "Контакты"], "ctaText": "Обсудить объект"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Архитектура и интерьеры • Москва",
                    "title": "Частные дома и общественные пространства под ключ",
                    "subtitle": "Берём на себя геологию, архитектурный проект, рабочие чертежи и авторский надзор до сдачи ключей.",
                    "primaryCta": "Обсудить объект",
                    "secondaryCta": "Портфолио",
                    "highlight": "47 реализованных объектов",
                    "image": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1400&q=80",
                },
            },
            {
                "id": "b3",
                "type": "gallery",
                "data": {
                    "title": "Реализованные объекты",
                    "subtitle": "Дома и интерьеры последних лет",
                    "items": [
                        {"title": "Дом в Переделкино", "tag": "340 м²", "description": "Клинкерный кирпич, лиственница и панорамное остекление.", "image": "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=800&q=80"},
                        {"title": "Офис на Яузе", "tag": "620 м²", "description": "Реконструкция кирпичного цеха 1928 года под IT-команду.", "image": "https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&w=800&q=80"},
                        {"title": "Павильон у воды", "tag": "95 м²", "description": "Автономный гостевой дом из термоясеня и стали.", "image": "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?auto=format&fit=crop&w=800&q=80"},
                    ],
                },
            },
            {
                "id": "b4",
                "type": "features",
                "data": {
                    "title": "Этапы работы",
                    "subtitle": "Фиксируем сроки и смету в договоре",
                    "items": [
                        {"title": "Концепция и 3D", "description": "Посадка дома на участок, планировки и фотореалистичные виды."},
                        {"title": "Рабочая документация", "description": "Полный альбом чертежей для строителей и инженерия."},
                        {"title": "Авторский надзор", "description": "Регулярные выезды на стройку и подбор материалов."},
                    ],
                },
            },
            {
                "id": "b5",
                "type": "contact",
                "data": {"title": "Расчёт стоимости проекта", "subtitle": "Пришлите площадь и участок — подготовим смету", "email": "arch@forma.ru", "phone": "+7 (495) 810-24-11", "address": "Москва, Хлебозавод, 9", "buttonText": "Отправить бриф"},
            },
            {"id": "b6", "type": "footer", "data": {"brand": brand, "copyright": "© 2026 ФОРМА БЮРО.", "links": ["Проекты", "Instagram", "Контакты"]}},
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
        short_desc = prompt.strip()[:120]
        blocks = [
            {"id": "b1", "type": "header", "data": {"brand": brand, "links": ["Возможности", "Тарифы", "Контакты"], "ctaText": "Начать"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Платформа под ключ",
                    "title": f"{brand}: понятный сервис для ваших клиентов",
                    "subtitle": f"Направление: {short_desc}. Прозрачные условия, быстрая связь и запуск без лишних задержек.",
                    "primaryCta": "Начать сейчас",
                    "secondaryCta": "Узнать подробнее",
                    "highlight": "Первая консультация бесплатно",
                    "image": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1200&q=80",
                    "items": [
                        {"label": "Запуск", "value": "от 3 дней"},
                        {"label": "Поддержка", "value": "24/7"},
                        {"label": "Договор", "value": "Фикс цена"},
                    ],
                },
            },
            {
                "id": "b3",
                "type": "features",
                "data": {
                    "title": "Что вы получаете",
                    "subtitle": "Конкретные детали без лишних обещаний",
                    "items": [
                        {"title": "Быстрый старт", "description": "Запускаем проект в кратчайшие сроки с понятным результатом."},
                        {"title": "Индивидуальный подход", "description": "Адаптируем решение под специфику вашей ниши."},
                        {"title": "Прозрачная смета", "description": "Фиксируем стоимость и сроки до начала работы."},
                    ],
                },
            },
            {
                "id": "b4",
                "type": "pricing",
                "data": {
                    "title": "Тарифы",
                    "subtitle": "Оплата картой или по СБП",
                    "items": [
                        {"name": "Базовый", "price": "3 900 ₽", "period": "/ мес", "popular": False, "features": ["Базовый доступ", "Поддержка в чате", "Быстрый старт"], "cta": "Выбрать"},
                        {"name": "Оптимальный", "price": "7 900 ₽", "period": "/ мес", "popular": True, "features": ["Полный набор", "Приоритетный ответ", "Персональный куратор"], "cta": "Подключить"},
                        {"name": "Про", "price": "14 900 ₽", "period": "/ мес", "popular": False, "features": ["Максимум опций", "Индивидуальная настройка", "Гарантия SLA"], "cta": "Обсудить"},
                    ],
                },
            },
            {
                "id": "b5",
                "type": "contact",
                "data": {"title": "Связаться с нами", "subtitle": "Отвечаем в течение 15 минут", "email": "hello@example.ru", "phone": "+7 (999) 240-18-90", "address": "Москва, центр", "buttonText": "Отправить заявку"},
            },
            {"id": "b6", "type": "footer", "data": {"brand": brand, "copyright": f"© 2026 {brand}.", "links": ["Политика", "Оферта", "Telegram"]}},
        ]

    return {"title": f"{brand} — официальный сайт", "theme": theme, "blocks": blocks}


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
