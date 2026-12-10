import re
import urllib.parse
from typing import Any

import httpx

VERIFIED_NICHE_PHOTOS: dict[str, list[dict[str, str]]] = {
    "coffee": [
        {
            "alt": "Чашка спешелти-капучино рядом со свежим круассаном",
            "url": "https://images.unsplash.com/photo-1565252556328-92ee4a9a0983?auto=format&fit=crop&w=1200&q=85",
        },
        {
            "alt": "Капучино в керамической кружке на деревянном столе",
            "url": "https://images.unsplash.com/photo-1613187869034-fa8e42b2ab1c?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Кофе и свежеиспечённая ремесленная выпечка",
            "url": "https://images.unsplash.com/photo-1515823662972-da6a2e4d3002?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Свежий миндальный круассан с корочкой",
            "url": "https://images.unsplash.com/photo-1555507036-ab1f4038808a?auto=format&fit=crop&w=1000&q=85",
        },
    ],
    "parkour": [
        {
            "alt": "Атлет в прыжке между бетонными конструкциями",
            "url": "https://images.unsplash.com/photo-1555131672-5fc5c9dec8dc?auto=format&fit=crop&w=1400&q=85",
        },
        {
            "alt": "Паркур-прыжок на кирпичную стену в городской среде",
            "url": "https://images.unsplash.com/photo-1569577976786-b530a0510682?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Динамичный фриран-прыжок на городской площадке",
            "url": "https://images.unsplash.com/photo-1787612498753-ed119ed7fa10?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Трюк и акробатика в воздухе на открытой локации",
            "url": "https://images.unsplash.com/photo-1575558012378-f3a9d0a979a4?auto=format&fit=crop&w=1000&q=85",
        },
    ],
    "fitness": [
        {
            "alt": "Просторный тренировочный зал со свободными весами",
            "url": "https://images.unsplash.com/photo-1623874514711-0f321325f318?auto=format&fit=crop&w=1400&q=85",
        },
        {
            "alt": "Тренажёрный зал с современным оборудованием",
            "url": "https://images.unsplash.com/photo-1728486145245-d4cb0c9c3470?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Зона функционального тренинга и стоек",
            "url": "https://images.unsplash.com/photo-1623874106686-5be2b325c8f1?auto=format&fit=crop&w=1000&q=85",
        },
    ],
    "yoga": [
        {
            "alt": "Светлая студия йоги с большими окнами",
            "url": "https://images.unsplash.com/photo-1761971975962-9cc397e2ba2a?auto=format&fit=crop&w=1200&q=85",
        },
        {
            "alt": "Практика осознанности и растяжки на коврике",
            "url": "https://images.unsplash.com/photo-1758599878920-d42cccc4aeca?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Минималистичное пространство для йоги и пилатеса",
            "url": "https://images.unsplash.com/photo-1761971975724-31001b4de0bf?auto=format&fit=crop&w=1000&q=85",
        },
    ],
    "clinic": [
        {
            "alt": "Современный стоматологический кабинет и оборудование",
            "url": "https://images.unsplash.com/photo-1629909613654-28e377c37b09?auto=format&fit=crop&w=1200&q=85",
        },
        {
            "alt": "Светлый кабинет с эргономичным креслом",
            "url": "https://images.unsplash.com/photo-1598256989800-fe5f95da9787?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Чистый медицинский кабинет с естественным светом",
            "url": "https://images.unsplash.com/photo-1728342057953-94bfad8f0e7e?auto=format&fit=crop&w=1000&q=85",
        },
    ],
    "architecture": [
        {
            "alt": "Минималистичный загородный дом с панорамным остеклением",
            "url": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1400&q=85",
        },
        {
            "alt": "Бетонная архитектура современного здания",
            "url": "https://images.unsplash.com/photo-1622396481322-3b83d186701b?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Архитектурный павильон из бетона на природном рельефе",
            "url": "https://images.unsplash.com/photo-1782890811564-9332ec0eb8be?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Светлое современное офисное пространство после реконструкции",
            "url": "https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&w=1000&q=85",
        },
    ],
    "beauty": [
        {
            "alt": "Минималистичное зеркало и рабочее место мастера",
            "url": "https://images.unsplash.com/photo-1595871151608-bc7abd1caca3?auto=format&fit=crop&w=1200&q=85",
        },
        {
            "alt": "Спокойный интерьер салона красоты и ухода",
            "url": "https://images.unsplash.com/photo-1693578538512-fc66f318c833?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Зона отдыха и спа-процедур в мягких тонах",
            "url": "https://images.unsplash.com/photo-1630595271375-5073a6c0638b?auto=format&fit=crop&w=1000&q=85",
        },
    ],
    "barbershop": [
        {
            "alt": "Классическое кресло в мужском барбершопе",
            "url": "https://images.unsplash.com/photo-1585747860715-2ba37e788b70?auto=format&fit=crop&w=1200&q=85",
        },
        {
            "alt": "Минималистичное рабочее место барбера",
            "url": "https://images.unsplash.com/photo-1621645582931-d1d3e6564943?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Мастер выполняет стрижку в салоне",
            "url": "https://images.unsplash.com/photo-1635273051937-a0ddef9573b6?auto=format&fit=crop&w=1000&q=85",
        },
    ],
    "restaurant": [
        {
            "alt": "Авторская подача блюда на керамической тарелке",
            "url": "https://images.unsplash.com/photo-1414235077428-338989a2e8c0?auto=format&fit=crop&w=1200&q=85",
        },
        {
            "alt": "Шеф-повар завершает подачу горячего блюда",
            "url": "https://images.unsplash.com/photo-1663530761401-15eefb544889?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Блюдо из лосося с гарниром и бокалом вина",
            "url": "https://images.unsplash.com/photo-1467003909585-2f8a72700288?auto=format&fit=crop&w=1000&q=85",
        },
    ],
    "education": [
        {
            "alt": "Командный воркшоп с ноутбуком на занятии",
            "url": "https://images.unsplash.com/photo-1531545514256-b1400bc00f31?auto=format&fit=crop&w=1200&q=85",
        },
        {
            "alt": "Разбор учебных проектов в группе с ментором",
            "url": "https://images.unsplash.com/photo-1522202176988-66273c2fd55f?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Индивидуальная работа и практика за ноутбуком",
            "url": "https://images.unsplash.com/photo-1522881193457-37ae97c905bf?auto=format&fit=crop&w=1000&q=85",
        },
    ],
    "fashion": [
        {
            "alt": "Минималистичная капсула одежды на деревянном рейле",
            "url": "https://images.unsplash.com/photo-1558769132-cb1aea458c5e?auto=format&fit=crop&w=1200&q=85",
        },
        {
            "alt": "Светлая коллекция одежды в шоуруме",
            "url": "https://images.unsplash.com/photo-1517502166878-35c93a0072f0?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Базовый гардероб из натуральных тканей",
            "url": "https://images.unsplash.com/photo-1540221652346-e5dd6b50f3e7?auto=format&fit=crop&w=1000&q=85",
        },
    ],
    "auto": [
        {
            "alt": "Автомобиль с включённой оптикой в тёмной студии детейлинга",
            "url": "https://images.unsplash.com/photo-1705563666935-4d0a72709948?auto=format&fit=crop&w=1200&q=85",
        },
        {
            "alt": "Спортивное купе в студии после полировки",
            "url": "https://images.unsplash.com/photo-1712214910040-1f7f5925b16a?auto=format&fit=crop&w=1000&q=85",
        },
    ],
    "agency": [
        {
            "alt": "Минималистичное рабочее место дизайнера и архитектора",
            "url": "https://images.unsplash.com/photo-1587522384446-64daf3e2689a?auto=format&fit=crop&w=1200&q=85",
        },
        {
            "alt": "Студия с рабочим столом и монитором",
            "url": "https://images.unsplash.com/photo-1493934558415-9d19f0b2b4d2?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Светлый стол для проектирования и обсуждения проектов",
            "url": "https://images.unsplash.com/photo-1705909770198-7e83c24e1616?auto=format&fit=crop&w=1000&q=85",
        },
    ],
    "saas": [
        {
            "alt": "Ноутбук и рабочее место продакт-инженера",
            "url": "https://images.unsplash.com/photo-1520583457224-aee11bad5112?auto=format&fit=crop&w=1200&q=85",
        },
        {
            "alt": "Тёмная рабочая станция с мониторами аналитики",
            "url": "https://images.unsplash.com/photo-1719400471588-575b23e27bd7?auto=format&fit=crop&w=1000&q=85",
        },
        {
            "alt": "Монитор с интерфейсом системы на тёмном фоне",
            "url": "https://images.unsplash.com/photo-1625838144804-300f3907c110?auto=format&fit=crop&w=1000&q=85",
        },
    ],
}

NICHE_KEYWORDS: list[tuple[tuple[str, ...], str, str]] = [
    (("паркур", "фриран", "акробат", "parkour"), "parkour", "parkour freerunning urban jump"),
    (("йога", "пилатес", "стретчинг", "yoga"), "yoga", "modern yoga studio interior"),
    (("фитнес", "тренаж", "кроссфит", "спорт", "зал", "бокс"), "fitness", "modern fitness gym training"),
    (("кофе", "кофейн", "обжар", "пекар", "круассан", "выпеч"), "coffee", "specialty coffee croissant cafe"),
    (("ресторан", "бистро", "кафе", "пицц", "суши", "кухн", "еда"), "restaurant", "fine dining dish restaurant"),
    (("барбер", "стрижк", "барбершоп"), "barbershop", "barber shop grooming chair"),
    (("красот", "салон", "маникюр", "спа", "косметолог", "уход"), "beauty", "minimalist skincare spa salon"),
    (("стоматолог", "клиник", "врач", "медиц", "здоров"), "clinic", "modern dental clinic interior"),
    (("архитектур", "интерьер", "бюро", "дом", "недвижимост", "ремонт"), "architecture", "modern concrete architecture house"),
    (("авто", "детейлинг", "машин", "шиномонтаж", "сервис авто"), "auto", "luxury car dark detailing studio"),
    (("одежд", "бренд", "фэшн", "магазин", "шоурум", "гардероб"), "fashion", "minimalist clothing rack showroom"),
    (("школ", "курс", "обучен", "ментор", "универ", "вебинар"), "education", "creative workshop students laptop"),
    (("студи", "агентств", "брендинг", "маркетинг", "дизайн"), "agency", "minimalist design studio workspace"),
    (("saas", "crm", "бот", "сервис", "аналитик", "платформ", "облак", "приложен", "api"), "saas", "modern developer laptop dark screen"),
]


def detect_niche_key(prompt: str, niche: str | None = None) -> tuple[str, str]:
    text = f"{prompt} {niche or ''}".lower()
    for keys, bucket, eng_query in NICHE_KEYWORDS:
        if any(k in text for k in keys):
            return bucket, eng_query
    ascii_words = re.findall(r"[a-z]{3,}", text)
    if ascii_words:
        return "agency", " ".join(ascii_words[:4])
    return "agency", "modern minimal design workspace"


async def fetch_photos_for_prompt(
    prompt: str,
    niche: str | None = None,
    limit: int = 5,
    allow_network: bool = True,
) -> list[dict[str, str]]:
    """Fetch curated photography matching the business prompt with guaranteed fallback."""
    bucket, eng_query = detect_niche_key(prompt, niche)
    fallback = VERIFIED_NICHE_PHOTOS.get(bucket, VERIFIED_NICHE_PHOTOS["agency"])

    if not allow_network:
        return fallback[:limit]

    try:
        search_url = f"https://unsplash.com/napi/search/photos?query={urllib.parse.quote(eng_query)}&per_page={limit + 3}"
        async with httpx.AsyncClient(timeout=4.0, follow_redirects=True) as client:
            resp = await client.get(search_url, headers={"User-Agent": "Mozilla/5.0"})
            if resp.status_code == 200:
                results = resp.json().get("results") or []
                photos: list[dict[str, str]] = []
                for item in results:
                    raw_url = (item.get("urls") or {}).get("regular", "")
                    if "images.unsplash.com/" not in raw_url:
                        continue
                    base_url = raw_url.split("?")[0] + "?auto=format&fit=crop&w=1200&q=85"
                    alt = item.get("alt_description") or item.get("description") or bucket
                    photos.append({"alt": str(alt)[:120], "url": base_url})
                    if len(photos) >= limit:
                        return photos
                if photos:
                    return photos
    except Exception:
        pass

    return fallback[:limit]


def get_fallback_photos(prompt: str, niche: str | None = None, limit: int = 5) -> list[dict[str, str]]:
    bucket, _ = detect_niche_key(prompt, niche)
    return VERIFIED_NICHE_PHOTOS.get(bucket, VERIFIED_NICHE_PHOTOS["agency"])[:limit]
