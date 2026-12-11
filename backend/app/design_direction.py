"""Orthogonal design direction engine (adapted from VoxelSite's DesignDirection).

Injects deliberate variety along hero archetype, typography pairing (all Cyrillic-safe
Google Fonts), color palette mood, layout grammar, border radius, and one signature
interaction/layout device so generated sites never converge to identical box templates.
"""

import hashlib
import random
from typing import Any

FONT_PAIRINGS: list[dict[str, str]] = [
    {
        "id": "editorial-serif",
        "display": "Cormorant Garamond",
        "body": "Inter",
        "mono": "JetBrains Mono",
        "tags": ["editorial", "serif", "warm", "luxury"],
        "desc": "Cormorant Garamond для крупных заголовков + Inter для чистого набора",
    },
    {
        "id": "brutalist-condensed",
        "display": "Oswald",
        "body": "Golos Text",
        "mono": "JetBrains Mono",
        "tags": ["brutalist", "sport", "bold", "dark"],
        "desc": "Oswald (высокий плотный заголовок) + Golos Text для фактурных блоков",
    },
    {
        "id": "modern-display",
        "display": "Unbounded",
        "body": "Onest",
        "mono": "JetBrains Mono",
        "tags": ["creative", "bold", "tech", "dark"],
        "desc": "Unbounded для выразительных акцентов + Onest для читаемого текста",
    },
    {
        "id": "classic-journal",
        "display": "Playfair Display",
        "body": "Manrope",
        "mono": "JetBrains Mono",
        "tags": ["serif", "editorial", "fashion", "warm"],
        "desc": "Playfair Display для журнальных заголовков + Manrope для сетки",
    },
    {
        "id": "clean-product",
        "display": "Golos Text",
        "body": "Inter",
        "mono": "JetBrains Mono",
        "tags": ["saas", "minimal", "modern", "clean"],
        "desc": "Golos Text + Inter — геометрическая чистота продуктовых интерфейсов",
    },
    {
        "id": "swiss-mono",
        "display": "Inter",
        "body": "Inter",
        "mono": "JetBrains Mono",
        "tags": ["swiss", "brutalist", "arch", "minimal"],
        "desc": "Inter в крупном масштабе + JetBrains Mono для технических подписей и индексов",
    },
]

HERO_ARCHETYPES: list[dict[str, Any]] = [
    {
        "id": "split-framed-photo",
        "text": "Двухколоночный первый экран 55/45: слева крупный заголовок и действие, справа высокая фотография в рамке или живая карточка ключевых параметров.",
    },
    {
        "id": "full-bleed-overlay",
        "text": "Широкоформатное фото на всю ширину экрана с затемняющим слоем bg-black/55 и чистым контрастным заголовком поверх кадра без лишних плашек.",
    },
    {
        "id": "asymmetric-editorial",
        "text": "Асимметричный журнальный верх: тонкая верхняя полоса с метаданными, гигантский заголовок по левому краю, описание и кнопка внизу справа, под ними широкий панорамный кадр.",
    },
    {
        "id": "product-live-mock",
        "text": "Тёмный или контрастный технологичный экран: слева сильный оффер без клише, справа — нарисованный средствами HTML/CSS/SVG макет рабочего интерфейса или графика с живыми метриками.",
    },
    {
        "id": "two-tone-split",
        "text": "Двухцветный разделённый экран 50/50 без зазоров (gap-0): левая половина — сплошной контрастный фон с текстом, правая половина — полноразмерная фотография от края до края.",
    },
    {
        "id": "typographic-statement",
        "text": "Монументальная типографика: крупный заголовок во всю ширину с 1-2 строками описания и горизонтальной разделительной линией вместо декоративных карточек.",
    },
]

LAYOUT_GRAMMARS: list[dict[str, str]] = [
    {
        "id": "bordered-1px-table",
        "text": "Секции разделены тонкими 1px линиями border-[var(--border)] (без фоновых серых коробок и теней на каждой карточке, как печатный каталог).",
    },
    {
        "id": "tabbed-interactive",
        "text": "В середине страницы интерактивный блок с работающими кнопками-табами на чистом JS (например, переключение категорий меню, программ или форматов) + плавная смена содержимого.",
    },
    {
        "id": "bento-asymmetric",
        "text": "Асимметричная bento-композиция в пропорции 7/5 или 2+1 (один крупный ведущий элемент + два компактных сопутствующих).",
    },
    {
        "id": "alternating-showcase",
        "text": "Чередующиеся ряды «фото слева + история справа» и «текст слева + фото справа» с чёткой типографикой и минимумом границ.",
    },
    {
        "id": "sticky-side-narrative",
        "text": "Двухколоночная секция: слева зафиксированный (md:sticky md:top-24) заголовок и описание подхода, справа прокручиваемый список нумерованных этапов 01, 02, 03, 04.",
    },
]

SIGNATURE_MOVES: list[str] = [
    "Крупные сквозные порядковые номера (01, 02, 03) в моноширинном шрифте у каждого направления или этапа",
    "Двухцветная бегущая строка (CSS marquee с паузой по наведению) с ключевыми тезисами или позициями",
    "Интерактивный переключатель вкладок или тарифов (Помесячно / На год) на vanilla JS внутри блока",
    "Акцентная сплошная полоса подвала или навигации с крупным названием бренда на всю ширину",
    "Список с точечным или строчным разделителем (название слева, цена/параметр в моноширинном шрифте справа)",
    "Крупная редакционная цитата или тезис владельца на всю ширину экрана между двумя разделительными линиями",
]

PALETTE_PRESETS: list[dict[str, str]] = [
    {
        "id": "espresso-paper",
        "name": "Тёплая бумага и терракота",
        "style": "light",
        "primaryColor": "#b45309",
        "bgColor": "#F6F0E4",
        "surfaceColor": "#FCF8F0",
        "textColor": "#231A15",
        "mutedColor": "#6b5b52",
        "borderColor": "rgba(35, 26, 21, 0.14)",
        "borderRadius": "10px",
    },
    {
        "id": "brutal-lime",
        "name": "Графит и кислотный лайм",
        "style": "dark",
        "primaryColor": "#b8f229",
        "bgColor": "#0A0A0C",
        "surfaceColor": "#141418",
        "textColor": "#F5F5F7",
        "mutedColor": "#9CA3AF",
        "borderColor": "rgba(255, 255, 255, 0.14)",
        "borderRadius": "2px",
    },
    {
        "id": "concrete-cobalt",
        "name": "Бетон и кобальт",
        "style": "light",
        "primaryColor": "#1D4ED8",
        "bgColor": "#EAE7DF",
        "surfaceColor": "#F5F3EE",
        "textColor": "#141413",
        "mutedColor": "#57534E",
        "borderColor": "rgba(20, 20, 19, 0.22)",
        "borderRadius": "0px",
    },
    {
        "id": "obsidian-indigo",
        "name": "Обсидиан и электрик индиго",
        "style": "dark",
        "primaryColor": "#6366f1",
        "bgColor": "#07090F",
        "surfaceColor": "#111624",
        "textColor": "#F8FAFC",
        "mutedColor": "#94A3B8",
        "borderColor": "rgba(255, 255, 255, 0.10)",
        "borderRadius": "14px",
    },
    {
        "id": "deep-forest-sand",
        "name": "Глубокая хвоя и песок",
        "style": "dark",
        "primaryColor": "#10b981",
        "bgColor": "#0B1B15",
        "surfaceColor": "#122920",
        "textColor": "#F1E9D6",
        "mutedColor": "#A7F3D0",
        "borderColor": "rgba(241, 233, 214, 0.16)",
        "borderRadius": "12px",
    },
    {
        "id": "mineral-sky",
        "name": "Чистый минерал и аквамарин",
        "style": "light",
        "primaryColor": "#0284c7",
        "bgColor": "#F8FAFC",
        "surfaceColor": "#FFFFFF",
        "textColor": "#0F172A",
        "mutedColor": "#475569",
        "borderColor": "rgba(15, 23, 42, 0.11)",
        "borderRadius": "16px",
    },
    {
        "id": "burgundy-ivory",
        "name": "Винный эдиториал и слоновая кость",
        "style": "light",
        "primaryColor": "#9F1239",
        "bgColor": "#FDFBF7",
        "surfaceColor": "#F5EFE6",
        "textColor": "#1F1215",
        "mutedColor": "#6E585D",
        "borderColor": "rgba(31, 18, 21, 0.14)",
        "borderRadius": "8px",
    },
    {
        "id": "charcoal-copper",
        "name": "Графит и медь",
        "style": "dark",
        "primaryColor": "#D97706",
        "bgColor": "#121110",
        "surfaceColor": "#1C1917",
        "textColor": "#F5F2EB",
        "mutedColor": "#A8A29E",
        "borderColor": "rgba(245, 242, 235, 0.14)",
        "borderRadius": "6px",
    },
]


def _pick_palette_for_prompt(
    prompt: str,
    niche: str | None,
    style: str | None,
    rng: random.Random,
) -> dict[str, str]:
    text = f"{prompt} {niche or ''}".lower()
    if any(k in text for k in ("барбер", "бритв", "barber", "тату", "мото")):
        return PALETTE_PRESETS[7]
    if any(k in text for k in ("авто", "детейлинг", "полиров", "плёнк")):
        return PALETTE_PRESETS[1]
    if any(k in text for k in ("ресторан", "бистро", "паст", "пицц", "суши", "кухн")):
        return PALETTE_PRESETS[6] if style != "dark" else PALETTE_PRESETS[7]
    if any(k in text for k in ("кофе", "пекар", "кондитер", "круассан", "кафе")):
        return PALETTE_PRESETS[0] if style != "dark" else PALETTE_PRESETS[7]
    if any(k in text for k in ("йога", "пилатес", "стретчинг")):
        return PALETTE_PRESETS[4] if style == "dark" else PALETTE_PRESETS[0]
    if any(k in text for k in ("паркур", "фриран", "фитнес", "бокс", "кроссфит", "трениров", "спорт")):
        return PALETTE_PRESETS[1]
    if any(k in text for k in ("курс", "школ", "обучен", "ментор", "интенсив")):
        return PALETTE_PRESETS[4] if style != "light" else PALETTE_PRESETS[5]
    if any(k in text for k in ("одежд", "шоурум", "гардероб", "худи", "тренч", "фэшн", "мода")):
        return PALETTE_PRESETS[6] if style != "dark" else PALETTE_PRESETS[3]
    if any(k in text for k in ("архитектур", "интерьер", "бюро", "бетон", "недвижим")):
        return PALETTE_PRESETS[2]
    if any(k in text for k in ("стоматолог", "клиник", "медиц", "врач")):
        return PALETTE_PRESETS[5]
    if any(k in text for k in ("красот", "салон", "маникюр", "спа")):
        return PALETTE_PRESETS[6] if style != "dark" else PALETTE_PRESETS[3]
    if any(k in text for k in ("saas", "crm", "сервис", "аналитик", "склад", "облак", "приложен", "бот", "api", "b2b")):
        return PALETTE_PRESETS[3] if style != "light" else PALETTE_PRESETS[5]

    candidates = [p for p in PALETTE_PRESETS if not style or p["style"] == style]
    return rng.choice(candidates or PALETTE_PRESETS)


def _pick_font_for_prompt(prompt: str, niche: str | None, palette: dict[str, str], rng: random.Random) -> dict[str, str]:
    text = f"{prompt} {niche or ''}".lower()
    if any(k in text for k in ("паркур", "фриран", "фитнес", "бокс", "спорт", "авто", "куртк")):
        return FONT_PAIRINGS[1]
    if any(k in text for k in ("барбер", "бритв", "ресторан", "театр", "вино", "керамик", "кофе", "пекар")):
        return FONT_PAIRINGS[0]
    if any(k in text for k in ("мода", "салон", "красот", "модел", "отель")):
        return FONT_PAIRINGS[3]
    if any(k in text for k in ("архитектур", "бюро", "инженер")):
        return FONT_PAIRINGS[5]
    if palette["style"] == "dark":
        return FONT_PAIRINGS[2] if "saas" in text or "crm" in text else rng.choice([FONT_PAIRINGS[2], FONT_PAIRINGS[4]])
    return rng.choice([FONT_PAIRINGS[4], FONT_PAIRINGS[0], FONT_PAIRINGS[5]])


def draw_design_direction(
    prompt: str,
    niche: str | None = None,
    style: str | None = None,
    colors: dict[str, str] | None = None,
    seed: str | None = None,
) -> dict[str, Any]:
    """Generate a coherent visual design direction tailored to niche + user preferences."""
    digest = seed or hashlib.sha1(f"{prompt}|{niche}|{style}".encode()).hexdigest()[:6]
    rng = random.Random(digest)

    palette = dict(_pick_palette_for_prompt(prompt, niche, style, rng))
    if colors:
        for k, v in colors.items():
            if v:
                palette[k] = v
        # Ensure readable border contrast if custom bg passed
        bg_hex = palette.get("bgColor", "#090d16").lstrip("#")
        if len(bg_hex) == 6:
            r, g, b = int(bg_hex[0:2], 16), int(bg_hex[2:4], 16), int(bg_hex[4:6], 16)
            luma = 0.299 * r + 0.587 * g + 0.114 * b
            is_dark = luma < 140
            palette["borderColor"] = "rgba(255,255,255,0.14)" if is_dark else "rgba(15,23,42,0.14)"
            if "textColor" not in (colors or {}):
                palette["textColor"] = "#F8FAFC" if is_dark else "#141413"
            if "surfaceColor" not in (colors or {}):
                palette["surfaceColor"] = "#141821" if is_dark else "#FFFFFF"
            if "mutedColor" not in (colors or {}):
                palette["mutedColor"] = "#94A3B8" if is_dark else "#57534E"

    fonts = _pick_font_for_prompt(prompt, niche, palette, rng)
    hero = rng.choice(HERO_ARCHETYPES)
    layout = rng.choice(LAYOUT_GRAMMARS)
    signature = rng.choice(SIGNATURE_MOVES)

    rendered = (
        f"=== ДИЗАЙН-КОНЦЕПЦИЯ ПРОЕКТА (seed {digest}) ===\n"
        f"Палитра: фон `{palette['bgColor']}`, карточки/поверхность `{palette['surfaceColor']}`, "
        f"текст `{palette['textColor']}`, вторичный `{palette['mutedColor']}`, "
        f"акцент `{palette['primaryColor']}`, скругление `{palette['borderRadius']}`.\n"
        f"Типографика: `{fonts['display']}` (заголовки) + `{fonts['body']}` (текст) + `{fonts['mono']}` (акценты/индексы).\n"
        f"Первый экран: {hero['text']}\n"
        f"Ритм и сетка: {layout['text']}\n"
        f"Фирменный приём: {signature}."
    )

    return {
        "seed": digest,
        "palette": palette,
        "fonts": fonts,
        "hero_archetype": hero,
        "layout_grammar": layout,
        "signature_move": signature,
        "rendered": rendered,
    }
