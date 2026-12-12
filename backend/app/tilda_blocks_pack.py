"""Open-source MIT-adapted Tailwind + HTML section pack (inspired by mertJF/tailblocks & Tilda Zero/Standard blocks)."""

from typing import Any

from .media_library import VERIFIED_NICHE_PHOTOS

_IMG_STUDIO = VERIFIED_NICHE_PHOTOS["agency"][0]["url"]
_IMG_COFFEE = VERIFIED_NICHE_PHOTOS["coffee"][0]["url"]
_IMG_ARCH = VERIFIED_NICHE_PHOTOS["architecture"][0]["url"]
_IMG_ARCH2 = VERIFIED_NICHE_PHOTOS["architecture"][1]["url"]
_IMG_SAAS = VERIFIED_NICHE_PHOTOS["saas"][0]["url"]
_IMG_FITNESS = VERIFIED_NICHE_PHOTOS["fitness"][0]["url"]
_IMG_BEAUTY = VERIFIED_NICHE_PHOTOS["beauty"][0]["url"]
_IMG_EDU = VERIFIED_NICHE_PHOTOS["education"][0]["url"]
_IMG_FASHION = VERIFIED_NICHE_PHOTOS["fashion"][0]["url"]


def _sec(bid: str, name: str, category: str, html: str) -> dict[str, Any]:
    return {
        "id": bid,
        "type": "section",
        "data": {"name": name, "category": category, "html": html.strip()},
    }


TAILBLOCKS_PRESETS: list[dict[str, Any]] = [
    {
        "type": "section",
        "label": "Hero с фото справа (Tailblocks)",
        "description": "Классический первый экран: заголовок, описание, 2 кнопки и фото справа",
        "category": "Первый экран",
        "default_data": {
            "name": "Hero с фото справа",
            "category": "hero",
            "html": f"""<section class="mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="grid grid-cols-1 items-center gap-10 md:grid-cols-12">
    <div class="md:col-span-6 space-y-5">
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Решение для бизнеса</div>
      <h1 class="font-display text-3xl sm:text-5xl font-extrabold leading-[1.06] text-[var(--text)]">Запускайте сильные проекты быстрее конкурентов</h1>
      <p class="text-base leading-relaxed text-[var(--muted)]">Прозрачные этапы, измеримый результат с первой недели и полная поддержка команды на всех стадиях запуска.</p>
      <div class="flex flex-col sm:flex-row gap-3 pt-1">
        <a href="#sf-contact" data-sf-specular class="inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]">Начать проект</a>
        <a href="#sf-features" class="inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-6 py-3.5 text-sm font-semibold">Смотреть кейсы</a>
      </div>
    </div>
    <div class="md:col-span-6">
      <img src="{_IMG_STUDIO}" alt="Рабочее пространство проекта" class="h-64 sm:h-96 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
    </div>
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Hero с формой заявки",
        "description": "Первый экран с встроенной формой быстрого расчёта или консультации",
        "category": "Первый экран",
        "default_data": {
            "name": "Hero с формой",
            "category": "hero",
            "html": """<section class="mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="grid grid-cols-1 items-center gap-10 md:grid-cols-12">
    <div class="md:col-span-7 space-y-5">
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Бесплатный аудит за 24 часа</div>
      <h1 class="font-display text-3xl sm:text-5xl font-extrabold leading-[1.06] text-[var(--text)]">Получите план роста продаж и расчёт бюджета</h1>
      <p class="text-base leading-relaxed text-[var(--muted)]">Разберём текущую воронку, покажем точки потери заявок и предложим пошаговую дорожную карту.</p>
    </div>
    <form class="md:col-span-5 rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 sm:p-7 space-y-4" onsubmit="event.preventDefault(); var b=this.querySelector('button[type=submit]'); b.innerText='Заявка отправлена!'; b.disabled=true;">
      <div class="text-lg font-bold text-[var(--text)]">Оставить заявку</div>
      <input type="text" required placeholder="Ваше имя" class="w-full rounded-[var(--radius)] border border-[var(--border)] bg-[var(--bg)] px-3.5 py-2.5 text-sm outline-none focus:border-[var(--primary)]" />
      <input type="text" required placeholder="Телефон или Telegram" class="w-full rounded-[var(--radius)] border border-[var(--border)] bg-[var(--bg)] px-3.5 py-2.5 text-sm outline-none focus:border-[var(--primary)]" />
      <button type="submit" data-sf-specular class="w-full rounded-[var(--radius)] bg-[var(--primary)] py-3 text-sm font-semibold text-[var(--on-primary)]">Получить расчёт</button>
      <div class="text-[11px] text-[var(--muted)]">Ответим в течение 15 минут в рабочее время</div>
    </form>
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Hero центрированный с витриной",
        "description": "Крупный заголовок по центру и широкое изображение продукта снизу",
        "category": "Первый экран",
        "default_data": {
            "name": "Hero витрина",
            "category": "hero",
            "html": f"""<section class="mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20 text-center">
  <div class="mx-auto max-w-3xl space-y-5">
    <div class="font-mono inline-flex items-center rounded-full border border-[var(--border)] bg-[var(--surface)] px-3.5 py-1 text-xs text-[var(--primary)]">Релиз 2026</div>
    <h1 class="font-display text-3xl sm:text-5xl md:text-6xl font-extrabold leading-[1.06] text-[var(--text)]">Единая система для работы команды и клиентов</h1>
    <p class="text-base sm:text-lg text-[var(--muted)]">Соберите задачи, аналитику и документы в одном понятном окне без десятков таблиц.</p>
    <div class="flex flex-col sm:flex-row justify-center gap-3 pt-2">
      <a href="#sf-contact" data-sf-specular class="inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]">Попробовать бесплатно</a>
      <a href="#sf-features" class="inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-6 py-3.5 text-sm font-semibold">Как это работает</a>
    </div>
  </div>
  <div class="mt-10 overflow-hidden rounded-[var(--radius)] border border-[var(--border)]">
    <img src="{_IMG_SAAS}" alt="Интерфейс сервиса" class="h-60 sm:h-[420px] w-full object-cover" />
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Этапы работы (Таймлайн)",
        "description": "Вертикальный пошаговый таймлайн с иконками и фото справа (Tailblocks)",
        "category": "Контент",
        "default_data": {
            "name": "Этапы работы",
            "category": "features",
            "html": f"""<section id="sf-steps" class="mx-auto max-w-6xl px-4 py-14 sm:px-6">
  <div class="mb-10"><div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Процесс</div><h2 class="font-display mt-2 text-3xl sm:text-4xl font-bold">Как мы работаем по шагам</h2></div>
  <div class="grid grid-cols-1 gap-10 md:grid-cols-12 md:items-center">
    <div class="md:col-span-6 space-y-6">
      <div class="flex gap-4">
        <div class="flex h-10 w-10 shrink-0 items-center justify-center rounded-full bg-[var(--primary)] font-mono text-xs font-bold text-[var(--on-primary)]">01</div>
        <div><h3 class="font-bold text-base">Бриф и аудит задачи</h3><p class="mt-1 text-sm text-[var(--muted)]">Фиксируем цели, сроки и ключевые метрики проекта за 30-минутный созвон.</p></div>
      </div>
      <div class="flex gap-4">
        <div class="flex h-10 w-10 shrink-0 items-center justify-center rounded-full bg-[var(--primary)] font-mono text-xs font-bold text-[var(--on-primary)]">02</div>
        <div><h3 class="font-bold text-base">Прототип и дизайн-концепт</h3><p class="mt-1 text-sm text-[var(--muted)]">Показываем структуру и визуальный стиль до начала основной сборки.</p></div>
      </div>
      <div class="flex gap-4">
        <div class="flex h-10 w-10 shrink-0 items-center justify-center rounded-full bg-[var(--primary)] font-mono text-xs font-bold text-[var(--on-primary)]">03</div>
        <div><h3 class="font-bold text-base">Сборка и тестирование</h3><p class="mt-1 text-sm text-[var(--muted)]">Проверяем адаптив, формы, скорость загрузки и подключаем аналитику.</p></div>
      </div>
      <div class="flex gap-4">
        <div class="flex h-10 w-10 shrink-0 items-center justify-center rounded-full border border-[var(--primary)] bg-[var(--surface)] font-mono text-xs font-bold text-[var(--primary)]">04</div>
        <div><h3 class="font-bold text-base">Запуск и поддержка</h3><p class="mt-1 text-sm text-[var(--muted)]">Публикуем проект, передаём доступы и остаёмся на связи в Telegram.</p></div>
      </div>
    </div>
    <div class="md:col-span-6">
      <img src="{_IMG_EDU}" alt="Командная работа над этапами" class="h-72 sm:h-96 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
    </div>
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Преимущества 3 колонки (Tailblocks)",
        "description": "Сетка из 3 карточек с бейджами и ссылками",
        "category": "Контент",
        "default_data": {
            "name": "Преимущества 3 колонки",
            "category": "features",
            "html": """<section id="sf-features" class="mx-auto max-w-6xl px-4 py-14 sm:px-6">
  <div class="mb-10 text-center max-w-2xl mx-auto">
    <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Возможности</div>
    <h2 class="font-display mt-2 text-3xl sm:text-4xl font-bold">Три опоры нашего подхода</h2>
  </div>
  <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
    <div data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 space-y-3">
      <div class="inline-flex h-10 w-10 items-center justify-center rounded-full bg-[var(--primary)]/15 text-[var(--primary)] font-mono text-sm font-bold">01</div>
      <h3 class="font-display text-xl font-bold">Прозрачная смета</h3>
      <p class="text-sm text-[var(--muted)] leading-relaxed">Стоимость фиксируется в договоре до старта и не меняется в процессе работы.</p>
    </div>
    <div data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 space-y-3">
      <div class="inline-flex h-10 w-10 items-center justify-center rounded-full bg-[var(--primary)]/15 text-[var(--primary)] font-mono text-sm font-bold">02</div>
      <h3 class="font-display text-xl font-bold">Адаптив под смартфоны</h3>
      <p class="text-sm text-[var(--muted)] leading-relaxed">Каждая секция проверяется на экранах от 375px до 1440px без горизонтального скролла.</p>
    </div>
    <div data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 space-y-3">
      <div class="inline-flex h-10 w-10 items-center justify-center rounded-full bg-[var(--primary)]/15 text-[var(--primary)] font-mono text-sm font-bold">03</div>
      <h3 class="font-display text-xl font-bold">Быстрая передача</h3>
      <p class="text-sm text-[var(--muted)] leading-relaxed">Готовый проект с инструкцией и подключённой аналитикой за 5–7 дней.</p>
    </div>
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Ключевые цифры (Статистика)",
        "description": "4 акцентных показателя бизнеса в карточках (Tailblocks)",
        "category": "Контент",
        "default_data": {
            "name": "Статистика и факты",
            "category": "stats",
            "html": """<section class="mx-auto max-w-6xl px-4 py-12 sm:px-6">
  <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
    <div data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 text-center"><div class="font-display text-3xl sm:text-4xl font-extrabold text-[var(--primary)]">140+</div><div class="mt-1.5 text-sm text-[var(--muted)]">запущенных проектов</div></div>
    <div data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 text-center"><div class="font-display text-3xl sm:text-4xl font-extrabold text-[var(--primary)]">98%</div><div class="mt-1.5 text-sm text-[var(--muted)]">клиентов продлевают работу</div></div>
    <div data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 text-center"><div class="font-display text-3xl sm:text-4xl font-extrabold text-[var(--primary)]">7 дней</div><div class="mt-1.5 text-sm text-[var(--muted)]">средний срок запуска</div></div>
    <div data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 text-center"><div class="font-display text-3xl sm:text-4xl font-extrabold text-[var(--primary)]">24/7</div><div class="mt-1.5 text-sm text-[var(--muted)]">поддержка в Telegram</div></div>
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Статьи и кейсы (3 карточки)",
        "description": "Блог / портфолио с фотографиями, категорией и заголовком (Tailblocks)",
        "category": "Контент",
        "default_data": {
            "name": "Кейсы и статьи",
            "category": "gallery",
            "html": f"""<section id="sf-cases" class="mx-auto max-w-6xl px-4 py-14 sm:px-6">
  <div class="mb-10 flex flex-col sm:flex-row sm:items-end justify-between gap-4">
    <div><div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Портфолио</div><h2 class="font-display mt-2 text-3xl sm:text-4xl font-bold">Свежие кейсы</h2></div>
    <a href="#sf-contact" class="text-sm font-semibold text-[var(--primary)] hover:underline">Обсудить похожий →</a>
  </div>
  <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
    <article class="overflow-hidden rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)]">
      <img src="{_IMG_ARCH}" alt="Кейс архитектуры" class="h-52 w-full object-cover" />
      <div class="p-6 space-y-2"><div class="font-mono text-xs uppercase text-[var(--primary)]">Недвижимость</div><h3 class="font-display text-xl font-bold">Ребрендинг загородного квартала</h3><p class="text-sm text-[var(--muted)]">Увеличили конверсию в запись на просмотр с 1.8% до 4.6% за 3 недели.</p></div>
    </article>
    <article class="overflow-hidden rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)]">
      <img src="{_IMG_COFFEE}" alt="Кейс кофейни" class="h-52 w-full object-cover" />
      <div class="p-6 space-y-2"><div class="font-mono text-xs uppercase text-[var(--primary)]">HoReCa</div><h3 class="font-display text-xl font-bold">Запуск сети кофеен в центре</h3><p class="text-sm text-[var(--muted)]">Сделали интерактивное меню и предзаказ, +38% к утреннему чеку.</p></div>
    </article>
    <article class="overflow-hidden rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)]">
      <img src="{_IMG_FASHION}" alt="Кейс бренда одежды" class="h-52 w-full object-cover" />
      <div class="p-6 space-y-2"><div class="font-mono text-xs uppercase text-[var(--primary)]">E-Commerce</div><h3 class="font-display text-xl font-bold">Лукбук капсульной коллекции</h3><p class="text-sm text-[var(--muted)]">Первая партия из 400 позиций распродана за 11 дней после запуска.</p></div>
    </article>
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Галерея 2+2 (Портфолио)",
        "description": "Крупная витрина фотографий с описанием над сеткой (Tailblocks)",
        "category": "Контент",
        "default_data": {
            "name": "Галерея проектов",
            "category": "gallery",
            "html": f"""<section class="mx-auto max-w-6xl px-4 py-14 sm:px-6">
  <div class="mb-10 grid grid-cols-1 md:grid-cols-12 gap-6 items-end">
    <h2 class="md:col-span-5 font-display text-3xl sm:text-4xl font-bold">Пространства и детали</h2>
    <p class="md:col-span-7 text-sm sm:text-base text-[var(--muted)]">Живые кадры реализованных объектов и студийной работы без ретуши и стоковых шаблонов.</p>
  </div>
  <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
    <img src="{_IMG_ARCH}" alt="Проект 1" class="h-64 sm:h-80 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
    <img src="{_IMG_ARCH2}" alt="Проект 2" class="h-64 sm:h-80 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
    <img src="{_IMG_STUDIO}" alt="Проект 3" class="h-64 sm:h-72 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
    <img src="{_IMG_BEAUTY}" alt="Проект 4" class="h-64 sm:h-72 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Крупная цитата-отзыв (Tailblocks)",
        "description": "Центрированный акцентный отзыв руководителя с должностью",
        "category": "Доверие",
        "default_data": {
            "name": "Цитата клиента",
            "category": "testimonials",
            "html": """<section class="mx-auto max-w-4xl px-4 py-16 sm:px-6 text-center">
  <div class="font-mono text-3xl text-[var(--primary)] mb-4">“</div>
  <blockquote class="font-display text-xl sm:text-2xl font-medium leading-relaxed text-[var(--text)]">
    Мы перенесли весь маркетинг на новую структуру за выходные. Конверсия в заявку выросла в два раза уже в первый месяц, а правки теперь вносим за пять минут сами.
  </blockquote>
  <div class="mx-auto my-6 h-1 w-10 rounded-full bg-[var(--primary)]"></div>
  <div class="font-semibold text-sm text-[var(--text)]">Алексей Соколов</div>
  <div class="text-xs text-[var(--muted)]">Основатель сети студий «Форма»</div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Отзывы 2 колонки (Tailblocks)",
        "description": "Две карточки с отзывами клиентов и должностями",
        "category": "Доверие",
        "default_data": {
            "name": "Отзывы клиентов",
            "category": "testimonials",
            "html": """<section class="mx-auto max-w-6xl px-4 py-14 sm:px-6">
  <h2 class="font-display mb-8 text-center text-3xl sm:text-4xl font-bold">Что говорят клиенты</h2>
  <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
    <div data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-7 space-y-4">
      <p class="text-sm sm:text-base leading-relaxed text-[var(--muted)]">«Нам нужен был сайт к запуску новой точки за 3 дня. Сразу попали в настроение бренда, мобильная версия открывается мгновенно, заявки падают прямо в Telegram.»</p>
      <div class="flex items-center gap-3 pt-2 border-t border-[var(--border)]">
        <div class="flex h-10 w-10 items-center justify-center rounded-full bg-[var(--primary)] font-bold text-xs text-[var(--on-primary)]">МК</div>
        <div><div class="text-sm font-bold">Мария Крылова</div><div class="text-xs text-[var(--muted)]">Управляющая бистро</div></div>
      </div>
    </div>
    <div data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-7 space-y-4">
      <p class="text-sm sm:text-base leading-relaxed text-[var(--muted)]">«Очень удобно, что можно поменять цены и заголовки прямо в превью и не ждать разработчика. Окупили подписку с первого же клиента.»</p>
      <div class="flex items-center gap-3 pt-2 border-t border-[var(--border)]">
        <div class="flex h-10 w-10 items-center justify-center rounded-full bg-[var(--primary)] font-bold text-xs text-[var(--on-primary)]">ДВ</div>
        <div><div class="text-sm font-bold">Дмитрий Волков</div><div class="text-xs text-[var(--muted)]">Руководитель детейлинг-студии</div></div>
      </div>
    </div>
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Команда проекта (Tailblocks)",
        "description": "Сетка специалистов с инициалом, ролью и специализацией",
        "category": "Доверие",
        "default_data": {
            "name": "Команда проекта",
            "category": "team",
            "html": """<section class="mx-auto max-w-6xl px-4 py-14 sm:px-6">
  <div class="mb-10 text-center max-w-2xl mx-auto">
    <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Люди</div>
    <h2 class="font-display mt-2 text-3xl sm:text-4xl font-bold">Кто работает над вашим проектом</h2>
  </div>
  <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5">
    <div class="flex items-center gap-4 rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5">
      <div class="flex h-14 w-14 shrink-0 items-center justify-center rounded-full bg-[var(--primary)] font-display text-lg font-bold text-[var(--on-primary)]">ИА</div>
      <div><div class="font-bold">Илья Андреев</div><div class="text-xs text-[var(--muted)]">Арт-директор и стратег</div></div>
    </div>
    <div class="flex items-center gap-4 rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5">
      <div class="flex h-14 w-14 shrink-0 items-center justify-center rounded-full bg-[var(--primary)] font-display text-lg font-bold text-[var(--on-primary)]">ЕС</div>
      <div><div class="font-bold">Екатерина Соколова</div><div class="text-xs text-[var(--muted)]">Ведущий продуктовый дизайнер</div></div>
    </div>
    <div class="flex items-center gap-4 rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5">
      <div class="flex h-14 w-14 shrink-0 items-center justify-center rounded-full bg-[var(--primary)] font-display text-lg font-bold text-[var(--on-primary)]">АМ</div>
      <div><div class="font-bold">Артём Морозов</div><div class="text-xs text-[var(--muted)]">Frontend &amp; анимации</div></div>
    </div>
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Прайс-таблица сравнения (Tilda)",
        "description": "Таблица тарифов и опций для наглядного выбора пакета (Tailblocks)",
        "category": "Тарифы",
        "default_data": {
            "name": "Таблица тарифов",
            "category": "pricing",
            "html": """<section id="sf-pricing-table" class="mx-auto max-w-5xl px-4 py-14 sm:px-6">
  <div class="mb-8 text-center">
    <h2 class="font-display text-3xl sm:text-4xl font-bold">Сравнение пакетов услуг</h2>
    <p class="mt-2 text-sm text-[var(--muted)]">Выберите формат под ваш масштаб и бюджет</p>
  </div>
  <div class="overflow-x-auto rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)]">
    <table class="w-full text-left text-sm">
      <thead class="border-b border-[var(--border)] bg-[var(--bg)]/60 font-mono text-xs uppercase text-[var(--muted)]">
        <tr><th class="px-5 py-3.5">Пакет</th><th class="px-5 py-3.5">Срок</th><th class="px-5 py-3.5">Поддержка</th><th class="px-5 py-3.5 text-right">Стоимость</th></tr>
      </thead>
      <tbody class="divide-y divide-[var(--border)]">
        <tr><td class="px-5 py-4 font-semibold">Старт (Лендинг)</td><td class="px-5 py-4 text-[var(--muted)]">5 дней</td><td class="px-5 py-4 text-[var(--muted)]">14 дней</td><td class="px-5 py-4 text-right font-mono font-bold text-[var(--primary)]">25 000 ₽</td></tr>
        <tr><td class="px-5 py-4 font-semibold">Бизнес (Многостраничный)</td><td class="px-5 py-4 text-[var(--muted)]">10 дней</td><td class="px-5 py-4 text-[var(--muted)]">30 дней</td><td class="px-5 py-4 text-right font-mono font-bold text-[var(--primary)]">49 000 ₽</td></tr>
        <tr><td class="px-5 py-4 font-semibold">Под ключ + Реклама</td><td class="px-5 py-4 text-[var(--muted)]">14 дней</td><td class="px-5 py-4 text-[var(--muted)]">60 дней</td><td class="px-5 py-4 text-right font-mono font-bold text-[var(--primary)]">79 000 ₽</td></tr>
      </tbody>
    </table>
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Полоса призыва CTA (Tailblocks)",
        "description": "Горизонтальный блок с крупным оффером и акцентной кнопкой",
        "category": "Тарифы",
        "default_data": {
            "name": "Полоса CTA",
            "category": "cta",
            "html": """<section class="mx-auto max-w-6xl px-4 py-12 sm:px-6">
  <div data-sf-shader class="flex flex-col md:flex-row md:items-center justify-between gap-6 rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-8 sm:p-10">
    <div class="max-w-xl">
      <h2 class="font-display text-2xl sm:text-3xl font-bold text-[var(--text)]">Готовы обсудить запуск на этой неделе?</h2>
      <p class="mt-2 text-sm text-[var(--muted)]">Забронируйте слот на бесплатную консультацию и получите расчёт сметы сегодня.</p>
    </div>
    <a href="#sf-contact" data-sf-specular class="shrink-0 inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-7 py-3.5 text-sm font-semibold text-[var(--on-primary)]">Обсудить задачу</a>
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Подписка / Захват в 1 строку",
        "description": "Компактная форма сбора почты или телефона (Tailblocks CTA-C)",
        "category": "Тарифы",
        "default_data": {
            "name": "Быстрый захват",
            "category": "cta",
            "html": """<section class="mx-auto max-w-4xl px-4 py-14 sm:px-6 text-center">
  <h2 class="font-display text-2xl sm:text-3xl font-bold">Получите чек-лист и презентацию в Telegram</h2>
  <p class="mt-2 text-sm text-[var(--muted)]">Оставьте контакт — отправим PDF с примерами и ценами без спама и навязчивых звонков.</p>
  <form class="mx-auto mt-6 flex max-w-lg flex-col sm:flex-row gap-3" onsubmit="event.preventDefault(); var b=this.querySelector('button'); b.innerText='Отправлено!'; b.disabled=true;">
    <input type="text" required placeholder="@telegram или +7 (999)..." class="flex-1 rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-4 py-3 text-sm outline-none focus:border-[var(--primary)]" />
    <button type="submit" data-sf-specular class="rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3 text-sm font-semibold text-[var(--on-primary)]">Получить PDF</button>
  </form>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Шапка с меню по центру",
        "description": "Адаптивная шапка с брендом, меню и мобильным бургером (Tailblocks)",
        "category": "Навигация",
        "default_data": {
            "name": "Шапка (центр)",
            "category": "header",
            "html": """<header class="sticky top-0 z-40 border-b border-[var(--border)] bg-[var(--bg)]/90 backdrop-blur-md">
  <div class="mx-auto flex max-w-6xl items-center justify-between gap-4 px-4 py-3.5 sm:px-6">
    <a href="#" class="font-display text-lg font-bold tracking-tight text-[var(--text)]">BRAND STUDIO</a>
    <nav class="hidden md:flex items-center gap-7 text-sm text-[var(--muted)]">
      <a href="#sf-features" class="hover:text-[var(--text)]">Услуги</a>
      <a href="#sf-steps" class="hover:text-[var(--text)]">Этапы</a>
      <a href="#sf-cases" class="hover:text-[var(--text)]">Кейсы</a>
      <a href="#sf-contact" class="hover:text-[var(--text)]">Контакты</a>
    </nav>
    <a href="#sf-contact" data-sf-specular class="rounded-[var(--radius)] bg-[var(--primary)] px-4 py-2 text-xs sm:text-sm font-semibold text-[var(--on-primary)]">Связаться</a>
  </div>
</header>""",
        },
    },
    {
        "type": "section",
        "label": "Подвал с 4 колонками (Tailblocks)",
        "description": "Полноценный футер с логотипом, описанием и колонками ссылок",
        "category": "Навигация",
        "default_data": {
            "name": "Подвал 4 колонки",
            "category": "footer",
            "html": """<footer class="border-t border-[var(--border)] bg-[var(--surface)]/40 px-4 py-12 sm:px-6">
  <div class="mx-auto max-w-6xl grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-8 text-sm">
    <div class="space-y-2">
      <div class="font-display text-lg font-bold text-[var(--text)]">BRAND STUDIO</div>
      <p class="text-xs text-[var(--muted)] leading-relaxed">Проектируем и запускаем современные цифровые продукты для бизнеса.</p>
    </div>
    <div class="space-y-2">
      <div class="font-mono text-xs uppercase text-[var(--primary)]">Разделы</div>
      <ul class="space-y-1.5 text-xs text-[var(--muted)]"><li><a href="#sf-features" class="hover:text-[var(--text)]">Возможности</a></li><li><a href="#sf-cases" class="hover:text-[var(--text)]">Кейсы</a></li><li><a href="#sf-pricing-table" class="hover:text-[var(--text)]">Тарифы</a></li></ul>
    </div>
    <div class="space-y-2">
      <div class="font-mono text-xs uppercase text-[var(--primary)]">Документы</div>
      <ul class="space-y-1.5 text-xs text-[var(--muted)]"><li>Политика конфиденциальности</li><li>Публичная оферта</li><li>Реквизиты</li></ul>
    </div>
    <div class="space-y-2">
      <div class="font-mono text-xs uppercase text-[var(--primary)]">Связь</div>
      <div class="text-xs text-[var(--muted)] space-y-1"><div>hello@brandstudio.ru</div><div>+7 (495) 123-45-67</div><div>Telegram · WhatsApp</div></div>
    </div>
  </div>
</footer>""",
        },
    },
]


def _p(idx: int) -> dict[str, Any]:
    return TAILBLOCKS_PRESETS[idx]


def build_tailblocks_templates() -> list[dict[str, Any]]:
    """Return 8 ready-to-use templates composed from MIT tailblocks-adapted sections."""

    def make_blocks(*indices: int) -> list[dict[str, Any]]:
        res = []
        for i, idx in enumerate(indices):
            preset = _p(idx)
            res.append({
                "id": f"tb_{i+1}",
                "type": "section",
                "data": {
                    "name": preset["default_data"]["name"],
                    "category": preset["default_data"]["category"],
                    "html": preset["default_data"]["html"],
                },
            })
        return res

    return [
        {
            "id": "consulting-legal",
            "name": "ВЕКТОР ПРАВО — Консалтинг и право",
            "category": "Агентства и услуги",
            "tier": "free",
            "description": "Строгий деловой шаблон с формой заявки на первом экране, этапами работы, таблицей тарифов и подвалом.",
            "theme": {
                "primaryColor": "#1d4ed8",
                "bgColor": "#090d16",
                "surfaceColor": "#111827",
                "textColor": "#f8fafc",
                "mutedColor": "#94a3b8",
                "borderColor": "rgba(255,255,255,0.12)",
                "fontFamily": "Inter, system-ui, sans-serif",
                "fontDisplay": "Manrope",
                "fontMono": "JetBrains Mono",
                "borderRadius": "10px",
                "heroEffect": "none",
                "cardEffect": "spotlight",
            },
            "blocks": make_blocks(14, 1, 3, 11, 8, 15),
        },
        {
            "id": "event-summit",
            "name": "TECH SUMMIT — Конференция и форум",
            "category": "Образование",
            "tier": "free",
            "description": "Эффектный лендинг делового события с витриной, цифрами участников, спикерами и быстрой регистрацией.",
            "theme": {
                "primaryColor": "#8b5cf6",
                "bgColor": "#07080d",
                "surfaceColor": "#131522",
                "textColor": "#f8fafc",
                "mutedColor": "#a1a1aa",
                "borderColor": "rgba(255,255,255,0.12)",
                "fontFamily": "Inter, system-ui, sans-serif",
                "fontDisplay": "Unbounded",
                "fontMono": "JetBrains Mono",
                "borderRadius": "14px",
                "heroEffect": "aurora",
                "cardEffect": "shader",
            },
            "blocks": make_blocks(14, 2, 5, 10, 13, 15),
        },
        {
            "id": "photo-portfolio",
            "name": "Артём Белов — Портфолио и продакшн",
            "category": "Портфолио",
            "tier": "free",
            "description": "Редакционное портфолио с крупной галереей работ 2+2, отзывами клиентов и формой заказа съёмки.",
            "theme": {
                "primaryColor": "#f59e0b",
                "bgColor": "#0c0c0e",
                "surfaceColor": "#16161a",
                "textColor": "#fafafa",
                "mutedColor": "#a1a1aa",
                "borderColor": "rgba(255,255,255,0.12)",
                "fontFamily": "Inter, system-ui, sans-serif",
                "fontDisplay": "Cormorant Garamond",
                "fontMono": "JetBrains Mono",
                "borderRadius": "6px",
                "heroEffect": "none",
                "cardEffect": "spotlight",
            },
            "blocks": make_blocks(14, 0, 7, 8, 12, 15),
        },
        {
            "id": "saas-light-metric",
            "name": "PulseMetrics — Светлый B2B SaaS",
            "category": "Технологии и SaaS",
            "tier": "free",
            "description": "Чистый светлый продуктовый лендинг с показателями эффективности, 3 опорами и формой триала.",
            "theme": {
                "primaryColor": "#2563eb",
                "bgColor": "#f8fafc",
                "surfaceColor": "#ffffff",
                "textColor": "#0f172a",
                "mutedColor": "#475569",
                "borderColor": "rgba(15,23,42,0.12)",
                "fontFamily": "Inter, system-ui, sans-serif",
                "fontDisplay": "Inter",
                "fontMono": "JetBrains Mono",
                "borderRadius": "12px",
                "heroEffect": "none",
                "cardEffect": "spotlight",
            },
            "blocks": make_blocks(14, 2, 4, 5, 11, 15),
        },
        {
            "id": "interior-atelier",
            "name": "ATELIER HOME — Дизайн интерьеров",
            "category": "Недвижимость и ремонт",
            "tier": "free",
            "description": "Тёплый светлый сайт студии дизайна с галереей проектов, этапами ремонта и отзывами владельцев квартир.",
            "theme": {
                "primaryColor": "#b45309",
                "bgColor": "#faf7f2",
                "surfaceColor": "#ffffff",
                "textColor": "#1c1917",
                "mutedColor": "#57534e",
                "borderColor": "rgba(28,25,23,0.12)",
                "fontFamily": "Inter, system-ui, sans-serif",
                "fontDisplay": "Playfair Display",
                "fontMono": "JetBrains Mono",
                "borderRadius": "8px",
                "heroEffect": "none",
                "cardEffect": "spotlight",
            },
            "blocks": make_blocks(14, 0, 7, 3, 9, 15),
        },
        {
            "id": "online-fitness-club",
            "name": "CORE CLUB — Фитнес и тренировки",
            "category": "Спорт и фитнес",
            "tier": "free",
            "description": "Энергичный тёмный сайт клуба с тарифами, командой тренеров, кейсами и захватом лидов.",
            "theme": {
                "primaryColor": "#84cc16",
                "bgColor": "#0a0c09",
                "surfaceColor": "#141812",
                "textColor": "#f7fee7",
                "mutedColor": "#a3b18a",
                "borderColor": "rgba(255,255,255,0.12)",
                "fontFamily": "'Golos Text', Inter, sans-serif",
                "fontDisplay": "Oswald",
                "fontMono": "JetBrains Mono",
                "borderRadius": "4px",
                "heroEffect": "none",
                "cardEffect": "shader",
            },
            "blocks": make_blocks(14, 1, 4, 10, 12, 15),
        },
        {
            "id": "agency-creative-pro",
            "name": "CRAFT DIGITAL — Креативное агентство",
            "category": "Агентства и услуги",
            "tier": "pro",
            "description": "Флагманский шаблон digital-агентства с кейсами, статистикой, командой и сравнением пакетов.",
            "theme": {
                "primaryColor": "#ec4899",
                "bgColor": "#09070d",
                "surfaceColor": "#14101c",
                "textColor": "#fdf2f8",
                "mutedColor": "#cbd5e1",
                "borderColor": "rgba(255,255,255,0.12)",
                "fontFamily": "Inter, system-ui, sans-serif",
                "fontDisplay": "Unbounded",
                "fontMono": "JetBrains Mono",
                "borderRadius": "16px",
                "heroEffect": "aurora",
                "cardEffect": "shader",
            },
            "blocks": make_blocks(14, 0, 6, 5, 10, 11, 15),
        },
        {
            "id": "b2b-logistics",
            "name": "CARGO LINE — Логистика и ВЭД",
            "category": "Услуги и авто",
            "tier": "pro",
            "description": "Корпоративный B2B-сайт грузоперевозок с калькуляцией заявки на первом экране, этапами и отзывами.",
            "theme": {
                "primaryColor": "#0ea5e9",
                "bgColor": "#080f18",
                "surfaceColor": "#0f1c2e",
                "textColor": "#f0f9ff",
                "mutedColor": "#94a3b8",
                "borderColor": "rgba(255,255,255,0.12)",
                "fontFamily": "Inter, system-ui, sans-serif",
                "fontDisplay": "Manrope",
                "fontMono": "JetBrains Mono",
                "borderRadius": "8px",
                "heroEffect": "none",
                "cardEffect": "spotlight",
            },
            "blocks": make_blocks(14, 1, 3, 5, 9, 13, 15),
        },
    ]
