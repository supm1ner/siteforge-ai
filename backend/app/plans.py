from dataclasses import dataclass


@dataclass(frozen=True)
class PlanConfig:
    id: str
    name: str
    price_rub: int
    max_sites: int | None
    max_blocks_per_site: int | None
    ai_generations_per_month: int
    allow_premium_templates: bool
    remove_watermark: bool
    allow_html_export: bool
    description: str
    features: tuple[str, ...]


PLANS: dict[str, PlanConfig] = {
    "free": PlanConfig(
        id="free",
        name="Старт (Free)",
        price_rub=0,
        max_sites=2,
        max_blocks_per_site=6,
        ai_generations_per_month=5,
        allow_premium_templates=False,
        remove_watermark=False,
        allow_html_export=False,
        description="Для знакомства с платформой и первых лендингов",
        features=(
            "До 2 сайтов",
            "До 6 блоков на странице",
            "5 ИИ-генераций в месяц",
            "Базовые шаблоны и публикация по ссылке",
        ),
    ),
    "pro": PlanConfig(
        id="pro",
        name="Про (Pro)",
        price_rub=790,
        max_sites=10,
        max_blocks_per_site=None,
        ai_generations_per_month=50,
        allow_premium_templates=True,
        remove_watermark=True,
        allow_html_export=False,
        description="Для фрилансеров, экспертов и малого бизнеса",
        features=(
            "До 10 сайтов",
            "Безлимитное количество блоков",
            "50 ИИ-генераций в месяц",
            "Все премиум-шаблоны",
            "Без бейджа SiteForge AI",
        ),
    ),
    "business": PlanConfig(
        id="business",
        name="Бизнес (Business)",
        price_rub=1990,
        max_sites=None,
        max_blocks_per_site=None,
        ai_generations_per_month=300,
        allow_premium_templates=True,
        remove_watermark=True,
        allow_html_export=True,
        description="Для агентств, студий и запуска проектов на потоке",
        features=(
            "Безлимит сайтов",
            "Безлимитное количество блоков",
            "300 ИИ-генераций в месяц",
            "Все премиум-шаблоны",
            "Экспорт чистого HTML",
        ),
    ),
}


def get_plan(plan_id: str) -> PlanConfig:
    return PLANS.get(plan_id, PLANS["free"])
