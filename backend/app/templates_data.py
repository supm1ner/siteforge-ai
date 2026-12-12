from typing import Any

from .demo_blueprints import (
    _architecture_blueprint,
    _clinic_or_beauty_blueprint,
    _coffee_blueprint,
    _contact_footer_block,
    _header_block,
    _parkour_blueprint,
    _saas_blueprint,
)
from .demo_blueprints_extra import (
    build_auto_blocks,
    build_education_blocks,
    build_fashion_blocks,
    build_restaurant_blocks,
    build_yoga_blocks,
)
from .media_library import VERIFIED_NICHE_PHOTOS
from .tilda_blocks_pack import TAILBLOCKS_PRESETS, build_tailblocks_templates

BLOCK_PRESETS: list[dict[str, Any]] = [
    {
        "type": "section",
        "label": "Разделённый Hero с фото",
        "description": "Две колонки: оффер, кнопки действий и фотография в рамке",
        "category": "Первый экран",
        "default_data": {
            "name": "Hero Split",
            "category": "hero",
            "html": """<section class="relative overflow-hidden mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-20">
  <div data-sf-hero-canvas></div>
  <div class="relative z-10 grid grid-cols-1 gap-8 md:grid-cols-12 md:items-center">
    <div class="md:col-span-6 space-y-5">
      <div class="font-mono inline-flex items-center rounded-full border border-[var(--border)] bg-[var(--surface)] px-3.5 py-1 text-xs text-[var(--primary)]">Новое направление</div>
      <h1 class="font-display text-3xl sm:text-5xl font-bold leading-[1.06] text-[var(--text)]">Заголовок вашего главного предложения</h1>
      <p class="text-base leading-relaxed text-[var(--muted)]">Короткое объяснение ценности для клиента: сроки, результат и чем вы отличаетесь от конкурентов.</p>
      <div class="flex flex-col sm:flex-row gap-3 pt-1">
        <a href="#sf-contact" data-sf-specular class="inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]">Оставить заявку</a>
        <a href="#sf-features" class="inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-6 py-3.5 text-sm font-semibold">Подробнее</a>
      </div>
    </div>
    <div class="md:col-span-6">
      <img src="https://images.unsplash.com/photo-1587522384446-64daf3e2689a?auto=format&fit=crop&w=1200&q=85" alt="" class="h-64 sm:h-80 md:h-[380px] w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
    </div>
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Bento-возможности",
        "description": "Асимметричная сетка преимуществ 7/5 с живыми акцентами",
        "category": "Контент",
        "default_data": {
            "name": "Bento секция",
            "category": "features",
            "html": """<section id="sf-features" class="mx-auto max-w-6xl px-4 py-14 sm:px-6">
  <div class="mb-8"><div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Подход</div><h2 class="font-display mt-2 text-3xl sm:text-4xl font-bold">Что входит в работу</h2></div>
  <div class="grid grid-cols-1 md:grid-cols-12 gap-5">
    <div data-sf-spotlight class="md:col-span-7 rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-7">
      <div class="font-mono text-xs text-[var(--primary)] mb-2">01 · ОСНОВА</div>
      <h3 class="font-display text-2xl font-bold">Понятный процесс с фиксированными этапами</h3>
      <p class="mt-2.5 text-sm leading-relaxed text-[var(--muted)]">Сразу согласуем сроки, стоимость и формат сдачи результата — без скрытых доплат по ходу проекта.</p>
    </div>
    <div data-sf-spotlight class="md:col-span-5 rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-7 space-y-4">
      <div><div class="font-mono text-xs text-[var(--primary)]">02 · СКОРОСТЬ</div><h3 class="font-bold mt-1">Быстрый старт за 1 день</h3><p class="mt-1 text-sm text-[var(--muted)]">Без лишних согласований.</p></div>
      <div class="border-t border-[var(--border)] pt-4"><div class="font-mono text-xs text-[var(--primary)]">03 · ГАРАНТИЯ</div><h3 class="font-bold mt-1">Поддержка команды</h3><p class="mt-1 text-sm text-[var(--muted)]">Прямой чат со специалистами.</p></div>
    </div>
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Бегущая строка тезисов",
        "description": "Горизонтальная лента преимуществ с паузой при наведении",
        "category": "Эффекты",
        "default_data": {
            "name": "Бегущая строка",
            "category": "features",
            "html": """<section class="overflow-hidden border-y border-[var(--border)] bg-[var(--surface)] py-4">
  <div class="sf-marquee-track font-mono text-xs sm:text-sm uppercase tracking-widest text-[var(--text)]">
    <div class="flex items-center gap-10 px-5"><span>Фиксированная смета</span><span class="text-[var(--primary)]">✦</span><span>Адаптив под все экраны</span><span class="text-[var(--primary)]">✦</span><span>Прямая связь без посредников</span><span class="text-[var(--primary)]">✦</span><span>Быстрый старт за 24 часа</span><span class="text-[var(--primary)]">✦</span></div>
    <div class="flex items-center gap-10 px-5"><span>Фиксированная смета</span><span class="text-[var(--primary)]">✦</span><span>Адаптив под все экраны</span><span class="text-[var(--primary)]">✦</span><span>Прямая связь без посредников</span><span class="text-[var(--primary)]">✦</span><span>Быстрый старт за 24 часа</span><span class="text-[var(--primary)]">✦</span></div>
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "FAQ Аккордеон",
        "description": "Раскрывающиеся ответы на частые вопросы клиентов",
        "category": "Контент",
        "default_data": {
            "name": "FAQ Аккордеон",
            "category": "faq",
            "html": """<section id="sf-faq" class="mx-auto max-w-4xl px-4 py-14 sm:px-6">
  <div class="mb-8 text-center">
    <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Частые вопросы</div>
    <h2 class="font-display mt-2 text-3xl sm:text-4xl font-bold text-[var(--text)]">Всё, что важно уточнить заранее</h2>
  </div>
  <div class="space-y-3">
    <details open class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5">
      <summary class="cursor-pointer font-semibold flex items-center justify-between gap-4"><span>Сколько времени занимает старт работы?</span><span class="font-mono text-xs text-[var(--primary)]">+</span></summary>
      <p class="mt-2.5 text-sm leading-relaxed text-[var(--muted)]">Первые результаты и план работ показываем уже в течение 24–48 часов после короткого брифа.</p>
    </details>
    <details class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5">
      <summary class="cursor-pointer font-semibold flex items-center justify-between gap-4"><span>Можно ли оплатить поэтапно или с расчётного счёта?</span><span class="font-mono text-xs text-[var(--primary)]">+</span></summary>
      <p class="mt-2.5 text-sm leading-relaxed text-[var(--muted)]">Да, принимаем оплату картой, по СБП и выставляем закрывающие документы для юрлиц и ИП.</p>
    </details>
    <details class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5">
      <summary class="cursor-pointer font-semibold flex items-center justify-between gap-4"><span>Есть ли гарантия и сопровождение после запуска?</span><span class="font-mono text-xs text-[var(--primary)]">+</span></summary>
      <p class="mt-2.5 text-sm leading-relaxed text-[var(--muted)]">После запуска остаёмся на связи в Telegram, отвечаем на вопросы команды и помогаем с доработками.</p>
    </details>
  </div>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Интерактивный прайс с табами",
        "description": "Тарифная сетка с переключателем помесячно / за год",
        "category": "Тарифы",
        "default_data": {
            "name": "Прайс с табами",
            "category": "pricing",
            "html": """<section id="sf-pricing" class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-14 sm:px-6">
  <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 mb-10">
    <div>
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Тарифы</div>
      <h2 class="font-display mt-2 text-3xl sm:text-4xl font-bold">Прозрачные форматы работы</h2>
    </div>
    <div class="inline-flex rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-1 text-xs font-semibold" data-sf-billing-tabs>
      <button type="button" data-bill="m" class="sf-bill-btn rounded-[calc(var(--radius)*0.7)] bg-[var(--primary)] text-[var(--on-primary)] px-4 py-2 transition">Месяц</button>
      <button type="button" data-bill="y" class="sf-bill-btn rounded-[calc(var(--radius)*0.7)] text-[var(--muted)] px-4 py-2 transition">Год · −20%</button>
    </div>
  </div>
  <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
    <div data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 flex flex-col justify-between">
      <div><h3 class="text-lg font-bold">Старт</h3><div class="font-display mt-3 text-3xl font-bold sf-price" data-m="9 900 ₽" data-y="7 900 ₽">9 900 ₽</div><p class="mt-2 text-xs text-[var(--muted)]">Для запуска первого проекта</p></div>
      <a href="#sf-contact" class="mt-6 block text-center rounded-[var(--radius)] border border-[var(--border)] py-2.5 text-sm font-semibold">Выбрать</a>
    </div>
    <div data-sf-shader class="rounded-[var(--radius)] border-2 border-[var(--primary)] bg-[var(--surface)] p-6 flex flex-col justify-between">
      <div><div class="flex justify-between items-center"><h3 class="text-lg font-bold">Про</h3><span class="rounded-full bg-[var(--primary)] px-2.5 py-0.5 text-[11px] font-bold text-[var(--on-primary)]">Хит</span></div><div class="font-display mt-3 text-3xl font-bold sf-price" data-m="24 900 ₽" data-y="19 900 ₽">24 900 ₽</div><p class="mt-2 text-xs text-[var(--muted)]">Полное сопровождение и аналитика</p></div>
      <a href="#sf-contact" data-sf-specular class="mt-6 block text-center rounded-[var(--radius)] bg-[var(--primary)] py-2.5 text-sm font-semibold text-[var(--on-primary)]">Выбрать Про</a>
    </div>
    <div data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 flex flex-col justify-between">
      <div><h3 class="text-lg font-bold">Команда</h3><div class="font-display mt-3 text-3xl font-bold sf-price" data-m="49 000 ₽" data-y="39 200 ₽">49 000 ₽</div><p class="mt-2 text-xs text-[var(--muted)]">Выделенный специалист и SLA</p></div>
      <a href="#sf-contact" class="mt-6 block text-center rounded-[var(--radius)] border border-[var(--border)] py-2.5 text-sm font-semibold">Обсудить</a>
    </div>
  </div>
  <script>
    (function(){
      document.querySelectorAll('[data-sf-billing-tabs]').forEach(function(wrap){
        var btns = wrap.querySelectorAll('.sf-bill-btn');
        var sec = wrap.closest('section');
        btns.forEach(function(b){
          b.addEventListener('click', function(){
            var mode = b.getAttribute('data-bill') === 'y' ? 'data-y' : 'data-m';
            btns.forEach(function(x){ x.classList.remove('bg-[var(--primary)]','text-[var(--on-primary)]'); x.classList.add('text-[var(--muted)]'); });
            b.classList.add('bg-[var(--primary)]','text-[var(--on-primary)]'); b.classList.remove('text-[var(--muted)]');
            sec.querySelectorAll('.sf-price').forEach(function(p){ p.textContent = p.getAttribute(mode) || p.textContent; });
          });
        });
      });
    })();
  </script>
</section>""",
        },
    },
    {
        "type": "section",
        "label": "Контакты и подвал",
        "description": "Форма заявки, контакты с иконками и аккуратный футер",
        "category": "Навигация",
        "default_data": {
            "name": "Контакты и подвал",
            "category": "contact",
            "html": """<div id="sf-contact" class="border-t border-[var(--border)] bg-[var(--surface)]/50">
  <section class="mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
    <div class="grid grid-cols-1 gap-10 md:grid-cols-12 md:items-start">
      <div class="md:col-span-5 space-y-3">
        <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Контакты</div>
        <h2 class="font-display text-3xl sm:text-4xl font-bold text-[var(--text)]">Обсудим вашу задачу</h2>
        <p class="text-sm text-[var(--muted)] leading-relaxed">Ответим в Telegram или перезвоним за 15 минут в рабочее время.</p>
        <div class="pt-4 space-y-2 text-sm border-t border-[var(--border)]">
          <div>+7 (495) 000-00-00</div>
          <div>hello@brand.ru</div>
          <div>Москва, ул. Покровка, 19</div>
        </div>
      </div>
      <form class="md:col-span-7 rounded-[var(--radius)] border border-[var(--border)] bg-[var(--bg)] p-6 space-y-4" onsubmit="event.preventDefault(); var b=this.querySelector('button[type=submit]'); b.innerText='Заявка отправлена!'; b.disabled=true;">
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <input type="text" required placeholder="Ваше имя" class="w-full rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-3.5 py-2.5 text-sm outline-none focus:border-[var(--primary)]" />
          <input type="text" required placeholder="Телефон или Telegram" class="w-full rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-3.5 py-2.5 text-sm outline-none focus:border-[var(--primary)]" />
        </div>
        <button type="submit" data-sf-specular class="w-full rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]">Отправить заявку</button>
      </form>
    </div>
  </section>
  <footer class="border-t border-[var(--border)] px-4 py-6 sm:px-6 text-xs text-[var(--muted)]">
    <div class="mx-auto max-w-6xl flex flex-col sm:flex-row items-center justify-between gap-3">
      <span class="font-display font-bold text-[var(--text)]">BrandName</span>
      <span>© 2026 Все права защищены</span>
    </div>
  </footer>
</div>""",
        },
    },
    {
        "type": "header",
        "label": "Шапка и меню",
        "description": "Логотип, ссылки навигации и кнопка действия",
        "category": "Навигация",
        "default_data": {
            "brand": "BrandName",
            "links": ["О нас", "Услуги", "Тарифы", "Контакты"],
            "ctaText": "Связаться",
        },
    },
    {
        "type": "hero",
        "label": "Главный экран (Hero)",
        "description": "Крупный заголовок, описание, две кнопки и акцентная карточка",
        "category": "Первый экран",
        "default_data": {
            "badge": "Новое поколение сервиса",
            "title": "Запустите проект быстрее, чем за один вечер",
            "subtitle": "Помогаем бизнесу привлекать клиентов, автоматизировать заявки и расти без лишних затрат.",
            "primaryCta": "Начать сейчас",
            "secondaryCta": "Узнать подробнее",
            "highlight": "Более 1 200 довольных клиентов по всей стране",
        },
    },
    {
        "type": "stats",
        "label": "Цифры и факты",
        "description": "4 ключевые метрики компании в одну строку",
        "category": "Доверие",
        "default_data": {
            "title": "Нам доверяют результат",
            "items": [
                {"value": "5+ лет", "label": "На рынке"},
                {"value": "1 400+", "label": "Проектов запущено"},
                {"value": "98%", "label": "Клиентов возвращаются"},
                {"value": "24/7", "label": "Поддержка"},
            ],
        },
    },
    {
        "type": "features",
        "label": "Преимущества / Услуги",
        "description": "Сетка карточек с ключевыми возможностями",
        "category": "Контент",
        "default_data": {
            "title": "Почему выбирают нас",
            "subtitle": "Всё необходимое для уверенного старта и масштабирования",
            "items": [
                {"title": "Быстрый запуск", "description": "Готовое решение за 1–3 дня без долгой настройки."},
                {"title": "Прозрачная цена", "description": "Фиксированная стоимость без скрытых доплат."},
                {"title": "Аналитика и рост", "description": "Понятные отчёты и постоянная оптимизация."},
            ],
        },
    },
    {
        "type": "gallery",
        "label": "Портфолио / Витрина",
        "description": "Карточки кейсов, товаров или проектов",
        "category": "Контент",
        "default_data": {
            "title": "Наши проекты",
            "subtitle": "Примеры работ, которыми мы гордимся",
            "items": [
                {"title": "Проект Аврора", "tag": "Дизайн + Сайт", "description": "Рост конверсии на 42% за первый месяц."},
                {"title": "ЭкоМаркет", "tag": "Интернет-магазин", "description": "Запуск каталога с онлайн-оплатой за 5 дней."},
                {"title": "ФинТех Про", "tag": "Веб-сервис", "description": "Личный кабинет и интеграция с CRM."},
            ],
        },
    },
    {
        "type": "pricing",
        "label": "Тарифы и цены",
        "description": "3 тарифных плана с выделением рекомендуемого",
        "category": "Продажи",
        "default_data": {
            "title": "Простые и понятные тарифы",
            "subtitle": "Выберите подходящий формат сотрудничества",
            "items": [
                {
                    "name": "Базовый",
                    "price": "4 900 ₽",
                    "period": "/ мес",
                    "popular": False,
                    "features": ["Базовый функционал", "Поддержка в чате", "До 3 проектов"],
                    "cta": "Выбрать",
                },
                {
                    "name": "Оптимальный",
                    "price": "9 900 ₽",
                    "period": "/ мес",
                    "popular": True,
                    "features": ["Все функции сервиса", "Приоритетная поддержка", "Персональный менеджер"],
                    "cta": "Подключить",
                },
                {
                    "name": "Корпоративный",
                    "price": "24 900 ₽",
                    "period": "/ мес",
                    "popular": False,
                    "features": ["Индивидуальные доработки", "SLA 99.9%", "Выделенная команда"],
                    "cta": "Обсудить",
                },
            ],
        },
    },
    {
        "type": "testimonials",
        "label": "Отзывы клиентов",
        "description": "Цитаты и оценки от реальных заказчиков",
        "category": "Доверие",
        "default_data": {
            "title": "Что говорят клиенты",
            "items": [
                {
                    "author": "Анна Соколова",
                    "role": "Основатель студии",
                    "text": "Собрали и запустили сайт за один вечер. Заявки пошли уже на следующий день!",
                },
                {
                    "author": "Дмитрий Волков",
                    "role": "Маркетолог",
                    "text": "Очень удобный редактор и отличные тексты — сэкономили минимум неделю работы.",
                },
            ],
        },
    },
    {
        "type": "faq",
        "label": "Вопросы и ответы (FAQ)",
        "description": "Раскрывающийся список частых вопросов",
        "category": "Доверие",
        "default_data": {
            "title": "Частые вопросы",
            "items": [
                {"q": "Как быстро можно запуститься?", "a": "Базовый запуск занимает от 15 минут до 1 дня."},
                {"q": "Можно ли менять всё самостоятельно?", "a": "Да, все тексты, цвета и блоки легко редактируются без кода."},
                {"q": "Какие способы оплаты доступны?", "a": "Банковские карты РФ, СБП и безналичный расчёт."},
            ],
        },
    },
    {
        "type": "cta",
        "label": "Призыв к действию (CTA)",
        "description": "Яркий блок для финального привлечения заявки",
        "category": "Продажи",
        "default_data": {
            "title": "Готовы обсудить ваш проект?",
            "subtitle": "Оставьте заявку прямо сейчас и получите бесплатную консультацию.",
            "ctaText": "Оставить заявку",
        },
    },
    {
        "type": "contact",
        "label": "Контакты и форма",
        "description": "Форма обратной связи и контактные данные",
        "category": "Связь",
        "default_data": {
            "title": "Свяжитесь с нами",
            "subtitle": "Отвечаем в течение 15 минут в рабочее время",
            "email": "hello@example.ru",
            "phone": "+7 (999) 123-45-67",
            "address": "Москва, ул. Тверская, 12",
            "buttonText": "Отправить сообщение",
        },
    },
    {
        "type": "footer",
        "label": "Подвал (Footer)",
        "description": "Копирайт, ссылки и краткое описание компании",
        "category": "Навигация",
        "default_data": {
            "brand": "BrandName",
            "copyright": "© 2026 Все права защищены.",
            "links": ["Политика конфиденциальности", "Оферта", "Поддержка"],
        },
    },
    {
        "type": "liquid_showcase",
        "label": "Орбиты (Liquid Circles)",
        "description": "Интерактивные вращающиеся кольца с эффектом жидкого стекла",
        "category": "Эффекты",
        "default_data": {
            "badge": "Интерактивная витрина",
            "title": "Экосистема направлений в одном движении",
            "subtitle": "Потяните орбиту курсором — сферы плавно смешиваются у границ кадра как жидкое стекло.",
            "items": [
                {"label": "Дизайн", "sub": "UI/UX", "color": "#6366f1"},
                {"label": "ИИ", "sub": "Auto", "color": "#06b6d4"},
                {"label": "Бренд", "sub": "Style", "color": "#eab308"},
                {"label": "Скорость", "sub": "30s", "color": "#10b981"},
                {"label": "СБП", "sub": "Pay", "color": "#ec4899"},
                {"label": "Код", "sub": "HTML", "color": "#8b5cf6"},
            ],
        },
    },
]
BLOCK_PRESETS.extend(TAILBLOCKS_PRESETS)


_coffee_tpl_blocks = _coffee_blueprint(
    "Покровка 19",
    VERIFIED_NICHE_PHOTOS["coffee"],
    {},
)
_parkour_tpl_blocks = _parkour_blueprint(
    "URBAN JUMP",
    VERIFIED_NICHE_PHOTOS["parkour"],
    {},
)
_arch_tpl_blocks = _architecture_blueprint(
    "ФОРМА БЮРО",
    VERIFIED_NICHE_PHOTOS["architecture"],
    {},
)
_saas_tpl_blocks = _saas_blueprint(
    "NovaAI",
    VERIFIED_NICHE_PHOTOS["saas"],
    {},
)
_beauty_tpl_blocks = _clinic_or_beauty_blueprint(
    "LUMIÉRE",
    VERIFIED_NICHE_PHOTOS["beauty"],
    {},
    is_beauty=True,
)
_clinic_tpl_blocks = _clinic_or_beauty_blueprint(
    "Estetica Clinic",
    VERIFIED_NICHE_PHOTOS["clinic"],
    {},
    is_beauty=False,
)
_course_tpl_blocks = build_education_blocks(
    "SkillPulse",
    "Профессия продуктового дизайнера: практика на реальных брифах",
    VERIFIED_NICHE_PHOTOS["education"],
    _header_block,
    _contact_footer_block,
)
_fashion_tpl_blocks = build_fashion_blocks(
    "MONO",
    VERIFIED_NICHE_PHOTOS["fashion"],
    _header_block,
    _contact_footer_block,
)
_restaurant_tpl_blocks = build_restaurant_blocks(
    "Solyanka Bistro",
    "Москва",
    VERIFIED_NICHE_PHOTOS["restaurant"],
    _header_block,
    _contact_footer_block,
)
_yoga_tpl_blocks = build_yoga_blocks(
    "PRANA SPACE",
    "Санкт-Петербург",
    VERIFIED_NICHE_PHOTOS["yoga"],
    _header_block,
    _contact_footer_block,
)
_auto_tpl_blocks = build_auto_blocks(
    "GARAGE 77",
    "Москва",
    VERIFIED_NICHE_PHOTOS["auto"],
    _header_block,
    _contact_footer_block,
)


TEMPLATES: list[dict[str, Any]] = [
    {
        "id": "saas-ai",
        "name": "NovaAI — SaaS и аналитика",
        "category": "Технологии и SaaS",
        "tier": "free",
        "description": "Тёмный SaaS-лендинг с живым UI-дашбордом, bento-сеткой и переключателем оплаты на год.",
        "theme": {
            "primaryColor": "#6366f1",
            "bgColor": "#07090F",
            "surfaceColor": "#111624",
            "textColor": "#F8FAFC",
            "mutedColor": "#94A3B8",
            "borderColor": "rgba(255,255,255,0.10)",
            "fontFamily": "Inter, system-ui, sans-serif",
            "fontDisplay": "Unbounded",
            "fontMono": "JetBrains Mono",
            "borderRadius": "14px",
            "heroEffect": "aurora",
            "cardEffect": "spotlight",
        },
        "blocks": _saas_tpl_blocks,
    },
    {
        "id": "coffee-bakery",
        "name": "Покровка 19 — Кофейня и пекарня",
        "category": "Кафе и рестораны",
        "tier": "free",
        "description": "Тёплый журнальный сайт с фотографиями, живым переключателем табов меню и бронированием.",
        "theme": {
            "primaryColor": "#b45309",
            "bgColor": "#F6F0E4",
            "surfaceColor": "#FCF8F0",
            "textColor": "#231A15",
            "mutedColor": "#6b5b52",
            "borderColor": "rgba(35,26,21,0.14)",
            "fontFamily": "Inter, system-ui, sans-serif",
            "fontDisplay": "Cormorant Garamond",
            "fontMono": "JetBrains Mono",
            "borderRadius": "10px",
            "heroEffect": "none",
            "cardEffect": "spotlight",
        },
        "blocks": _coffee_tpl_blocks,
    },
    {
        "id": "agency-studio",
        "name": "ФОРМА БЮРО — Архитектура и студия",
        "category": "Агентства и услуги",
        "tier": "free",
        "description": "Бетонная редакционная вёрстка с интерактивным индексом объектов и жёсткой модульной сеткой.",
        "theme": {
            "primaryColor": "#1D4ED8",
            "bgColor": "#EAE7DF",
            "surfaceColor": "#F5F3EE",
            "textColor": "#141413",
            "mutedColor": "#57534E",
            "borderColor": "rgba(20,20,19,0.22)",
            "fontFamily": "Inter, system-ui, sans-serif",
            "fontDisplay": "Inter",
            "fontMono": "JetBrains Mono",
            "borderRadius": "0px",
            "heroEffect": "none",
            "cardEffect": "none",
        },
        "blocks": _arch_tpl_blocks,
    },
    {
        "id": "parkour-urban",
        "name": "URBAN JUMP — Паркур и спорт",
        "category": "Спорт и фитнес",
        "tier": "free",
        "description": "Дерзкий брутализм с плотной типографикой Oswald, зонами зала и расчётом абонементов.",
        "theme": {
            "primaryColor": "#b8f229",
            "bgColor": "#0A0A0C",
            "surfaceColor": "#141418",
            "textColor": "#F5F5F7",
            "mutedColor": "#9CA3AF",
            "borderColor": "rgba(255,255,255,0.14)",
            "fontFamily": "'Golos Text', Inter, sans-serif",
            "fontDisplay": "Oswald",
            "fontMono": "JetBrains Mono",
            "borderRadius": "2px",
            "heroEffect": "none",
            "cardEffect": "shader",
        },
        "blocks": _parkour_tpl_blocks,
    },
    {
        "id": "online-course",
        "name": "SkillPulse — Онлайн-школа",
        "category": "Образование",
        "tier": "pro",
        "description": "Интенсивный лендинг онлайн-курса со sticky-программой по неделям, тарифами и формой куратора.",
        "theme": {
            "primaryColor": "#10b981",
            "bgColor": "#061512",
            "surfaceColor": "#0d2620",
            "textColor": "#ecfdf5",
            "mutedColor": "#a7f3d0",
            "borderColor": "rgba(167,243,208,0.16)",
            "fontFamily": "Inter, system-ui, sans-serif",
            "fontDisplay": "Manrope",
            "fontMono": "JetBrains Mono",
            "borderRadius": "16px",
            "heroEffect": "aurora",
            "cardEffect": "shader",
        },
        "blocks": _course_tpl_blocks,
    },
    {
        "id": "beauty-salon",
        "name": "Lumiére — Салон красоты и клиника",
        "category": "Красота и здоровье",
        "tier": "pro",
        "description": "Эстетичный премиальный сайт с фотоколлажем, прайс-карточками и FAQ для бьюти и клиник.",
        "theme": {
            "primaryColor": "#9F1239",
            "bgColor": "#FDFBF7",
            "surfaceColor": "#F5EFE6",
            "textColor": "#1F1215",
            "mutedColor": "#6E585D",
            "borderColor": "rgba(31,18,21,0.14)",
            "fontFamily": "Manrope, sans-serif",
            "fontDisplay": "Playfair Display",
            "fontMono": "JetBrains Mono",
            "borderRadius": "10px",
        },
        "blocks": _beauty_tpl_blocks,
    },
    {
        "id": "clinic-care",
        "name": "Estetica Clinic — Стоматология и медицина",
        "category": "Красота и здоровье",
        "tier": "free",
        "description": "Спокойный светлый лендинг клиники с реальными фото кабинетов и фиксированной сметой.",
        "theme": {
            "primaryColor": "#0284c7",
            "bgColor": "#F8FAFC",
            "surfaceColor": "#FFFFFF",
            "textColor": "#0F172A",
            "mutedColor": "#475569",
            "borderColor": "rgba(15,23,42,0.12)",
            "fontFamily": "Inter, system-ui, sans-serif",
            "fontDisplay": "Golos Text",
            "fontMono": "JetBrains Mono",
            "borderRadius": "14px",
        },
        "blocks": _clinic_tpl_blocks,
    },
    {
        "id": "fitness-club",
        "name": "PULSE — Фитнес и йога",
        "category": "Спорт и фитнес",
        "tier": "pro",
        "description": "Динамичный тёмный шаблон с неоновым акцентом для фитнес-клуба и студий.",
        "theme": {
            "primaryColor": "#84cc16",
            "bgColor": "#0a0a0a",
            "surfaceColor": "#171717",
            "textColor": "#fafafa",
            "mutedColor": "#a3a3a3",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "12px",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "PULSE CLUB", "links": ["Направления", "Абонементы", "Тренеры"], "ctaText": "Пробная тренировка"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Твоя лучшая форма",
                    "title": "Тренировки, на которые хочется возвращаться",
                    "subtitle": "Тренажёрный зал, функциональный тренинг, йога и SPA-зона в одном абонементе.",
                    "primaryCta": "Записаться на пробное",
                    "secondaryCta": "Выбрать карту",
                    "highlight": "Первая персональная тренировка в подарок",
                },
            },
            {
                "id": "b3",
                "type": "pricing",
                "data": {
                    "title": "Клубные карты",
                    "subtitle": "Без скрытых платежей и с заморозкой",
                    "items": [
                        {"name": "Дневная", "price": "2 900 ₽", "period": "/ мес", "popular": False, "features": ["Вход с 07:00 до 17:00", "Все тренажёры", "Сауна"], "cta": "Оформить"},
                        {"name": "Безлимит", "price": "4 500 ₽", "period": "/ мес", "popular": True, "features": ["Круглосуточный доступ", "Групповые программы", "30 дней заморозки"], "cta": "Выбрать"},
                        {"name": "С тренером", "price": "11 900 ₽", "period": "/ мес", "popular": False, "features": ["8 персональных занятий", "План питания", "Полный безлимит"], "cta": "Начать"},
                    ],
                },
            },
            {"id": "b4", "type": "footer", "data": {"brand": "PULSE CLUB", "copyright": "© 2026 PULSE Fitness", "links": ["Расписание", "Клубы", "Контакты"]}},
        ],
    },
    {
        "id": "real-estate",
        "name": "ARCHI — Недвижимость",
        "category": "Недвижимость и ремонт",
        "tier": "pro",
        "description": "Солидный архитектурный шаблон для застройщика, агентства или дизайн-бюро интерьеров.",
        "theme": {
            "primaryColor": "#ca8a04",
            "bgColor": "#111111",
            "surfaceColor": "#1c1c1c",
            "textColor": "#f5f5f4",
            "mutedColor": "#a8a29e",
            "fontFamily": "Georgia, serif",
            "borderRadius": "8px",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "ARCHI ESTATE", "links": ["Объекты", "О компании", "Ипотека"], "ctaText": "Подобрать объект"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Премиальная недвижимость",
                    "title": "Архитектура, созданная для жизни и инвестиций",
                    "subtitle": "Подбор квартир в новостройках и загородных резиденций напрямую от застройщиков без комиссии.",
                    "primaryCta": "Получить каталог",
                    "secondaryCta": "Консультация",
                    "highlight": "Более 150 закрытых лотов с дисконтом до 12%",
                },
            },
            {
                "id": "b3",
                "type": "gallery",
                "data": {
                    "title": "Актуальные проекты",
                    "subtitle": "Дома с готовой отделкой и видовыми террасами",
                    "items": [
                        {"title": "ЖК Резиденция Парк", "tag": "от 18.5 млн ₽", "description": "Панорамные окна, закрытый двор без машин."},
                        {"title": "Клубный дом Сосны", "tag": "от 32 млн ₽", "description": "Всего 24 квартиры, подземный паркинг."},
                        {"title": "Вилла Нова", "tag": "от 45 млн ₽", "description": "Загородный комплекс в 15 минутах от центра."},
                    ],
                },
            },
            {"id": "b4", "type": "footer", "data": {"brand": "ARCHI ESTATE", "copyright": "© 2026 Archi Estate", "links": ["Каталог", "Ипотека", "Контакты"]}},
        ],
    },
    {
        "id": "ecommerce-brand",
        "name": "MONO — Магазин и бренд",
        "category": "Магазины и бренды",
        "tier": "pro",
        "description": "Редакционный лукбук локального бренда одежды с живыми фотографиями коллекции и заявкой на примерку.",
        "theme": {
            "primaryColor": "#111827",
            "bgColor": "#FAFAFA",
            "surfaceColor": "#FFFFFF",
            "textColor": "#0F172A",
            "mutedColor": "#64748B",
            "borderColor": "rgba(15,23,42,0.12)",
            "fontFamily": "Inter, system-ui, sans-serif",
            "fontDisplay": "Cormorant Garamond",
            "fontMono": "JetBrains Mono",
            "borderRadius": "8px",
            "heroEffect": "none",
            "cardEffect": "spotlight",
        },
        "blocks": _fashion_tpl_blocks,
    },
    {
        "id": "nordic-store",
        "name": "Nordic Store — Скандинавский магазин",
        "category": "Магазины и бренды",
        "tier": "free",
        "description": "Светлая витрина для товаров для дома, керамики и декора (по мотивам tailwindtoolbox/Nordic-Store).",
        "theme": {
            "primaryColor": "#b45309",
            "bgColor": "#faf9f6",
            "surfaceColor": "#ffffff",
            "textColor": "#1c1917",
            "mutedColor": "#57534e",
            "fontFamily": "Georgia, serif",
            "borderRadius": "8px",
            "heroEffect": "none",
            "textEffect": "blur",
            "cardEffect": "spotlight",
            "microControls": "classic",
            "buttonEffect": "classic",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "NORDIC", "links": ["Каталог", "О бренде", "Доставка"], "ctaText": "Корзина"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Новая коллекция для дома",
                    "title": "Спокойные вещи из натурального дерева и глины",
                    "subtitle": "Ручная работа локальных мастерских с доставкой по всей стране.",
                    "primaryCta": "Открыть каталог",
                    "secondaryCta": "О материалах",
                    "highlight": "Бесплатная доставка от 5 000 ₽",
                },
            },
            {
                "id": "b3",
                "type": "gallery",
                "data": {
                    "title": "Популярные товары",
                    "subtitle": "Отобранные предметы интерьера",
                    "items": [
                        {"title": "Керамическая ваза", "tag": "3 200 ₽", "description": "Матовая глазурь, высота 24 см."},
                        {"title": "Дубовый поднос", "tag": "2 800 ₽", "description": "Массив дуба, пропитка льняным маслом."},
                        {"title": "Льняной плед", "tag": "4 900 ₽", "description": "100% умягчённый лён, 140×200 см."},
                    ],
                },
            },
            {"id": "b4", "type": "footer", "data": {"brand": "NORDIC", "copyright": "© 2026 Nordic Store.", "links": ["Доставка", "Возврат", "Контакты"]}},
        ],
    },
    {
        "id": "app-showcase",
        "name": "AppPulse — Мобильное приложение",
        "category": "Технологии и SaaS",
        "tier": "free",
        "description": "Контрастный промо-лендинг мобильного приложения с частицами (по мотивам tailwindtoolbox/App-Landing-Page).",
        "theme": {
            "primaryColor": "#0ea5e9",
            "bgColor": "#0f172a",
            "surfaceColor": "#1e293b",
            "textColor": "#f8fafc",
            "mutedColor": "#94a3b8",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "16px",
            "heroEffect": "particles",
            "textEffect": "blur",
            "cardEffect": "spotlight",
            "microControls": "rubber",
            "buttonEffect": "specular",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "AppPulse", "links": ["Функции", "Скриншоты", "Отзывы"], "ctaText": "Скачать"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "iOS и Android",
                    "title": "Привычки, бюджет и задачи в одном приложении",
                    "subtitle": "Синхронизация между телефоном и компьютером без подписок на десятки утилит.",
                    "primaryCta": "Скачать в App Store",
                    "secondaryCta": "Google Play",
                    "highlight": "Более 80 000 установок",
                },
            },
            {
                "id": "b3",
                "type": "features",
                "data": {
                    "title": "Что внутри",
                    "subtitle": "Быстро, без рекламы и лишних экранов",
                    "items": [
                        {"title": "Офлайн-режим", "description": "Все заметки и расходы доступны даже в самолёте."},
                        {"title": "Умные напоминания", "description": "Привязка к времени и геопозиции."},
                        {"title": "Экспорт в CSV", "description": "Выгружайте отчёты в один клик."},
                    ],
                },
            },
            {"id": "b4", "type": "footer", "data": {"brand": "AppPulse", "copyright": "© 2026 AppPulse.", "links": ["App Store", "Google Play", "Поддержка"]}},
        ],
    },
    {
        "id": "shadcn-vue-kit",
        "name": "Shadcn Vue — SaaS Стартер",
        "category": "Технологии и SaaS",
        "tier": "free",
        "description": "Полноценный тёмный SaaS-лендинг с отзывами, тарифами и FAQ (по мотивам leoMirandaa/shadcn-vue-landing-page).",
        "theme": {
            "primaryColor": "#f97316",
            "bgColor": "#09090b",
            "surfaceColor": "#18181b",
            "textColor": "#fafafa",
            "mutedColor": "#a1a1aa",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "12px",
            "heroEffect": "aurora",
            "textEffect": "blur",
            "cardEffect": "spotlight",
            "microControls": "rubber",
            "buttonEffect": "specular",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "VeloKit", "links": ["Возможности", "Тарифы", "FAQ", "Контакты"], "ctaText": "Начать"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Vue 3 + TypeScript",
                    "title": "Запускайте B2B-сервисы быстрее без ручной вёрстки",
                    "subtitle": "Готовые секции с тёмной темой, формами и тарифами для продуктовых команд.",
                    "primaryCta": "Попробовать бесплатно",
                    "secondaryCta": "Документация",
                    "highlight": "Открытый стек и чистый код",
                },
            },
            {
                "id": "b3",
                "type": "features",
                "data": {
                    "title": "Ключевые модули",
                    "subtitle": "Собрано для быстрой проверки гипотез",
                    "items": [
                        {"title": "Единые токены", "description": "Меняйте цвета и радиусы на всём сайте за секунду."},
                        {"title": "Форма заявок", "description": "Встроенный сбор контактов без сторонних виджетов."},
                        {"title": "Адаптив под мобильные", "description": "Корректная сетка от 375px до широких мониторов."},
                    ],
                },
            },
            {
                "id": "b4",
                "type": "pricing",
                "data": {
                    "title": "Тарифы",
                    "subtitle": "Без скрытых платежей",
                    "items": [
                        {"name": "Старт", "price": "0 ₽", "period": "/ мес", "popular": False, "features": ["1 проект", "Базовые блоки", "Сообщество"], "cta": "Начать"},
                        {"name": "Команда", "price": "2 900 ₽", "period": "/ мес", "popular": True, "features": ["До 10 проектов", "Все блоки", "Приоритетная помощь"], "cta": "Выбрать"},
                        {"name": "Студия", "price": "7 900 ₽", "period": "/ мес", "popular": False, "features": ["Безлимит", "Экспорт HTML", "Выделенный менеджер"], "cta": "Подключить"},
                    ],
                },
            },
            {"id": "b5", "type": "footer", "data": {"brand": "VeloKit", "copyright": "© 2026 VeloKit.", "links": ["GitHub", "Тарифы", "Контакты"]}},
        ],
    },
    {
        "id": "cruip-open",
        "name": "Open Dark — ИИ и Open-Source",
        "category": "Технологии и SaaS",
        "tier": "pro",
        "description": "Культовый тёмный лендинг с WebGL-шейдером карточек (по мотивам cruip/open-react-template).",
        "theme": {
            "primaryColor": "#6366f1",
            "bgColor": "#0b0f19",
            "surfaceColor": "#151c2c",
            "textColor": "#f1f5f9",
            "mutedColor": "#94a3b8",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "14px",
            "heroEffect": "aurora-particles",
            "textEffect": "blur",
            "cardEffect": "shader",
            "microControls": "rubber",
            "buttonEffect": "specular",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "OPEN LAB", "links": ["Платформа", "Кейсы", "Тарифы"], "ctaText": "Демо"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Инфраструктура для команд",
                    "title": "Инструменты разработки, которые не тормозят релизы",
                    "subtitle": "Автоматические превью, мониторинг ошибок и деплой одной кнопкой.",
                    "primaryCta": "Запустить проект",
                    "secondaryCta": "Смотреть кейсы",
                    "highlight": "99.99% стабильности в продакшене",
                },
            },
            {
                "id": "b3",
                "type": "features",
                "data": {
                    "title": "Построен для скорости",
                    "subtitle": "Всё работает прямо из браузера",
                    "items": [
                        {"title": "Мгновенные ветки", "description": "Отдельный стенд под каждый pull request."},
                        {"title": "Логи и метрики", "description": "Поиск по ошибкам за миллисекунды."},
                        {"title": "Контроль доступа", "description": "Роли для разработчиков, QA и менеджеров."},
                    ],
                },
            },
            {
                "id": "b4",
                "type": "cta",
                "data": {"title": "Готовы ускорить команду?", "subtitle": "Подключите репозиторий и получите первый стенд за 2 минуты.", "ctaText": "Проведите для старта", "ctaMode": "slide"},
            },
            {"id": "b5", "type": "footer", "data": {"brand": "OPEN LAB", "copyright": "© 2026 Open Lab.", "links": ["Документация", "Статус", "Telegram"]}},
        ],
    },
    {
        "id": "cruip-simple-light",
        "name": "Simple Light — Светлый SaaS",
        "category": "Технологии и SaaS",
        "tier": "pro",
        "description": "Чистый светлый корпоративный SaaS-лендинг (по мотивам cruip/tailwind-landing-page-template).",
        "theme": {
            "primaryColor": "#2563eb",
            "bgColor": "#f8fafc",
            "surfaceColor": "#ffffff",
            "textColor": "#0f172a",
            "mutedColor": "#475569",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "12px",
            "heroEffect": "none",
            "textEffect": "blur",
            "cardEffect": "spotlight",
            "microControls": "rubber",
            "buttonEffect": "specular",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "SimpleCloud", "links": ["Продукт", "Цены", "Клиенты"], "ctaText": "Войти"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "B2B-платформа",
                    "title": "Прозрачная аналитика финансов для растущего бизнеса",
                    "subtitle": "Сводите выручку, расходы и прогнозы кассовых разрывов без таблиц вручную.",
                    "primaryCta": "Начать 14 дней бесплатно",
                    "secondaryCta": "Запросить демо",
                    "highlight": "Подключение банковских выписок за 3 минуты",
                },
            },
            {
                "id": "b3",
                "type": "stats",
                "data": {
                    "title": "В цифрах",
                    "items": [
                        {"value": "3 200+", "label": "Компаний"},
                        {"value": "4 часа", "label": "Экономии в день"},
                        {"value": "152-ФЗ", "label": "Полное соответствие"},
                        {"value": "99.9%", "label": "Аптайм"},
                    ],
                },
            },
            {"id": "b4", "type": "footer", "data": {"brand": "SimpleCloud", "copyright": "© 2026 SimpleCloud.", "links": ["Тарифы", "Оферта", "Контакты"]}},
        ],
    },
    {
        "id": "elevate-business",
        "name": "Elevate — Корпоративный бизнес",
        "category": "Агентства и услуги",
        "tier": "pro",
        "description": "Солидный сайт для консалтинга, IT-интегратора и B2B-агентства (по мотивам spacemadev/elevate).",
        "theme": {
            "primaryColor": "#10b981",
            "bgColor": "#111827",
            "surfaceColor": "#1f2937",
            "textColor": "#f9fafb",
            "mutedColor": "#9ca3af",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "12px",
            "heroEffect": "aurora",
            "textEffect": "blur",
            "cardEffect": "spotlight",
            "microControls": "rubber",
            "buttonEffect": "specular",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "ELEVATE", "links": ["Услуги", "Проекты", "О нас", "Контакты"], "ctaText": "Консультация"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Стратегия и внедрение",
                    "title": "Помогаем компаниям переходить на современные процессы",
                    "subtitle": "Аудит, внедрение CRM и разработка внутренних порталов под ключ.",
                    "primaryCta": "Обсудить задачу",
                    "secondaryCta": "Наши кейсы",
                    "highlight": "Работаем по договору с фиксированными этапами",
                },
            },
            {
                "id": "b3",
                "type": "features",
                "data": {
                    "title": "Направления работы",
                    "subtitle": "Комплексное сопровождение бизнеса",
                    "items": [
                        {"title": "Цифровой аудит", "description": "Находим узкие места в воронке и обработке заявок."},
                        {"title": "Автоматизация CRM", "description": "Связываем сайт, телефонию и мессенджеры."},
                        {"title": "Обучение команды", "description": "Регламенты и поддержка сотрудников после запуска."},
                    ],
                },
            },
            {
                "id": "b4",
                "type": "contact",
                "data": {"title": "Оставьте заявку на аудит", "subtitle": "Ответим в течение рабочего дня", "email": "hello@elevate.ru", "phone": "+7 (495) 777-12-34", "address": "Москва, Пресненская наб., 8", "buttonText": "Отправить"},
            },
            {"id": "b5", "type": "footer", "data": {"brand": "ELEVATE", "copyright": "© 2026 Elevate Group.", "links": ["Услуги", "Кейсы", "Контакты"]}},
        ],
    },
    {
        "id": "desgy-agency",
        "name": "Desgy — Креативное агентство",
        "category": "Агентства и услуги",
        "tier": "pro",
        "description": "Яркий сайт для digital-агентства с интерактивными орбитами Liquid Circles (по мотивам GetNextjsTemplates/desgy).",
        "theme": {
            "primaryColor": "#3b82f6",
            "bgColor": "#060608",
            "surfaceColor": "#111218",
            "textColor": "#f8fafc",
            "mutedColor": "#94a3b8",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "18px",
            "heroEffect": "liquid-circles",
            "textEffect": "blur",
            "cardEffect": "shader",
            "microControls": "rubber",
            "buttonEffect": "specular",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "DESGY", "links": ["Работы", "Экспертиза", "Контакты"], "ctaText": "Бриф"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Digital-агентство",
                    "title": "Проектируем бренды и сайты с характером",
                    "subtitle": "От исследования аудитории до запуска интерактивных веб-проектов.",
                    "primaryCta": "Заполнить бриф",
                    "secondaryCta": "Портфолио",
                    "highlight": "Более 60 запущенных проектов",
                },
            },
            {
                "id": "b3",
                "type": "liquid_showcase",
                "data": {
                    "badge": "Экспертиза",
                    "title": "Сферы, с которыми мы работаем",
                    "subtitle": "Потяните орбиту мышкой, чтобы раскрутить направления.",
                    "items": [
                        {"label": "Финтех", "sub": "B2B", "color": "#3b82f6"},
                        {"label": "Ритейл", "sub": "Shop", "color": "#ec4899"},
                        {"label": "EdTech", "sub": "Курсы", "color": "#10b981"},
                        {"label": "Медиа", "sub": "Бренд", "color": "#f59e0b"},
                        {"label": "SaaS", "sub": "Cloud", "color": "#6366f1"},
                        {"label": "HoReCa", "sub": "Кафе", "color": "#ef4444"},
                    ],
                },
            },
            {"id": "b4", "type": "footer", "data": {"brand": "DESGY", "copyright": "© 2026 Desgy Studio.", "links": ["Behance", "Telegram", "Почта"]}},
        ],
    },
    {
        "id": "chatdeck-ai",
        "name": "ChatDeck — ИИ-чат и поддержка",
        "category": "Технологии и SaaS",
        "tier": "free",
        "description": "Стильный SaaS-лендинг для ИИ-ассистента и чат-платформы (по мотивам ShadcnDeck/chatdeck).",
        "theme": {
            "primaryColor": "#8b5cf6",
            "bgColor": "#09090b",
            "surfaceColor": "#141418",
            "textColor": "#fafafa",
            "mutedColor": "#a1a1aa",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "14px",
            "heroEffect": "aurora",
            "textEffect": "blur",
            "cardEffect": "spotlight",
            "microControls": "rubber",
            "buttonEffect": "specular",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "ChatDeck", "links": ["Функции", "Интеграции", "Тарифы"], "ctaText": "Подключить"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "ИИ-оператор 24/7",
                    "title": "Отвечайте клиентам в мессенджерах за 3 секунды",
                    "subtitle": "Обучается на вашей базе знаний и передаёт сложные диалоги менеджерам.",
                    "primaryCta": "Запустить бесплатно",
                    "secondaryCta": "Смотреть демо",
                    "highlight": "Подключение Telegram и WhatsApp за 5 минут",
                },
            },
            {
                "id": "b3",
                "type": "features",
                "data": {
                    "title": "Как работает ChatDeck",
                    "subtitle": "Меньше нагрузки на первую линию поддержки",
                    "items": [
                        {"title": "Единое окно", "description": "Все диалоги из сайта, Telegram и VK в одной ленте."},
                        {"title": "Умная база знаний", "description": "Загрузите PDF или ссылку на сайт — бот готов к ответам."},
                        {"title": "Передача в CRM", "description": "Автоматическое создание карточки сделки по итогам чата."},
                    ],
                },
            },
            {"id": "b4", "type": "footer", "data": {"brand": "ChatDeck", "copyright": "© 2026 ChatDeck.", "links": ["Документация", "Тарифы", "Telegram"]}},
        ],
    },
    {
        "id": "bedim-model",
        "name": "Atelier Model — Мода и портфолио",
        "category": "Магазины и бренды",
        "tier": "pro",
        "description": "Эстетичный фэшн-лендинг с редакционной типографикой (по мотивам bedimcode/model-landing-page).",
        "theme": {
            "primaryColor": "#d97706",
            "bgColor": "#141210",
            "surfaceColor": "#201d1a",
            "textColor": "#f5f2eb",
            "mutedColor": "#a8a29e",
            "fontFamily": "Georgia, serif",
            "borderRadius": "6px",
            "heroEffect": "none",
            "textEffect": "blur",
            "cardEffect": "spotlight",
            "microControls": "classic",
            "buttonEffect": "specular",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "ATELIER", "links": ["Коллекции", "Съёмки", "Агентство"], "ctaText": "Букинг"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Сезон Весна / Лето",
                    "title": "Эстетика кадра, линии силуэта и чистый свет",
                    "subtitle": "Продюсирование рекламных кампаний, лукбуков и подбор моделей для брендов одежды.",
                    "primaryCta": "Заказать съёмку",
                    "secondaryCta": "Портфолио",
                    "highlight": "Работаем в Москве, Петербурге и Европе",
                },
            },
            {
                "id": "b3",
                "type": "gallery",
                "data": {
                    "title": "Избранные кампейны",
                    "subtitle": "Съёмки последних сезонов",
                    "items": [
                        {"title": "Монохром Осень", "tag": "Лукбук", "description": "Студийная серия на средний формат для бренда верхней одежды."},
                        {"title": "Солнце на бетоне", "tag": "Кампейн", "description": "Выездная съёмка летней капсулы на побережье."},
                        {"title": "Линия формы", "tag": "Эдиториал", "description": "Журнальная история для печатного издания."},
                    ],
                },
            },
            {"id": "b4", "type": "footer", "data": {"brand": "ATELIER", "copyright": "© 2026 Atelier Model.", "links": ["Портфолио", "Букинг", "Контакты"]}},
        ],
    },
    {
        "id": "bedim-jacket",
        "name": "Apex Jacket — Витрина товара",
        "category": "Магазины и бренды",
        "tier": "pro",
        "description": "Смелый продуктовый лендинг для бренда верхней одежды и стритвира (по мотивам bedimcode/responsive-jacket).",
        "theme": {
            "primaryColor": "#ef4444",
            "bgColor": "#0c0c0e",
            "surfaceColor": "#18181b",
            "textColor": "#fafafa",
            "mutedColor": "#a1a1aa",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "12px",
            "heroEffect": "particles",
            "textEffect": "blur",
            "cardEffect": "shader",
            "microControls": "rubber",
            "buttonEffect": "specular",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "APEX WEAR", "links": ["Модели", "Ткани", "Доставка"], "ctaText": "Заказать"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Лимитированный дроп",
                    "title": "Мембранная куртка для города и непогоды",
                    "subtitle": "Защита от ветра и дождя 20 000 мм, проклеенные швы и анатомический крой.",
                    "primaryCta": "Купить за 14 900 ₽",
                    "secondaryCta": "Таблица размеров",
                    "highlight": "Бесплатная примерка перед оплатой",
                },
            },
            {
                "id": "b3",
                "type": "stats",
                "data": {
                    "title": "Характеристики ткани",
                    "items": [
                        {"value": "20 000", "label": "Водостойкость (мм)"},
                        {"value": "480 г", "label": "Вес куртки"},
                        {"value": "−15 °C", "label": "Комфорт с флисом"},
                        {"value": "2 года", "label": "Гарантия на швы"},
                    ],
                },
            },
            {"id": "b4", "type": "footer", "data": {"brand": "APEX WEAR", "copyright": "© 2026 Apex Wear.", "links": ["Доставка", "Обмен", "Telegram"]}},
        ],
    },
    {
        "id": "hannah-saas",
        "name": "Clarity — Лёгкий светлый SaaS",
        "category": "Технологии и SaaS",
        "tier": "free",
        "description": "Воздушный светлый лендинг с акцентом на читаемость (по мотивам hannah-wright/saas-landing-page-template).",
        "theme": {
            "primaryColor": "#4f46e5",
            "bgColor": "#ffffff",
            "surfaceColor": "#f4f4f5",
            "textColor": "#18181b",
            "mutedColor": "#52525b",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "16px",
            "heroEffect": "none",
            "textEffect": "blur",
            "cardEffect": "spotlight",
            "microControls": "rubber",
            "buttonEffect": "classic",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "Clarity", "links": ["Возможности", "Тарифы", "FAQ"], "ctaText": "Начать"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Порядок в задачах",
                    "title": "Планируйте спринты без перегруженных таблиц",
                    "subtitle": "Доска задач, тайм-трекер и отчёты по проектам для команд до 50 человек.",
                    "primaryCta": "Создать пространство",
                    "secondaryCta": "Посмотреть пример",
                    "highlight": "Бесплатно для команд до 5 человек",
                },
            },
            {
                "id": "b3",
                "type": "faq",
                "data": {
                    "title": "Частые вопросы",
                    "items": [
                        {"q": "Можно ли перенести задачи из Trello или Jira?", "a": "Да, импорт занимает 1 минуту через JSON или CSV."},
                        {"q": "Есть ли мобильное приложение?", "a": "Доступно на iOS и Android с мгновенной синхронизацией."},
                    ],
                },
            },
            {"id": "b4", "type": "footer", "data": {"brand": "Clarity", "copyright": "© 2026 Clarity App.", "links": ["Тарифы", "Блог", "Поддержка"]}},
        ],
    },
    {
        "id": "astroship-startup",
        "name": "Astroship — Стартап и маркетинг",
        "category": "Технологии и SaaS",
        "tier": "free",
        "description": "Чёткий маркетинговый шаблон с высокой конверсией (по мотивам surjithctly/astroship).",
        "theme": {
            "primaryColor": "#0f172a",
            "bgColor": "#ffffff",
            "surfaceColor": "#f1f5f9",
            "textColor": "#0f172a",
            "mutedColor": "#475569",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "10px",
            "heroEffect": "none",
            "textEffect": "blur",
            "cardEffect": "spotlight",
            "microControls": "rubber",
            "buttonEffect": "classic",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "Astroship", "links": ["Функции", "Тарифы", "Блог", "Контакты"], "ctaText": "Попробовать"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Быстрый старт",
                    "title": "Маркетинговый сайт, который загружается мгновенно",
                    "subtitle": "Чёткая структура оффера, блок тарифов и форма сбора лидов без лишнего кода.",
                    "primaryCta": "Начать работу",
                    "secondaryCta": "Смотреть тарифы",
                    "highlight": "Оптимизировано для рекламы и SEO",
                },
            },
            {
                "id": "b3",
                "type": "pricing",
                "data": {
                    "title": "Прозрачные тарифы",
                    "subtitle": "Выберите план под вашу команду",
                    "items": [
                        {"name": "Личный", "price": "0 ₽", "period": "/ мес", "popular": False, "features": ["Базовый сайт", "Форма заявки", "SSL"], "cta": "Выбрать"},
                        {"name": "Стартап", "price": "1 900 ₽", "period": "/ мес", "popular": True, "features": ["Свой домен", "Аналитика", "Интеграции CRM"], "cta": "Подключить"},
                        {"name": "Компания", "price": "5 900 ₽", "period": "/ мес", "popular": False, "features": ["До 20 сайтов", "Приоритет", "SLA 99.9%"], "cta": "Обсудить"},
                    ],
                },
            },
            {"id": "b4", "type": "footer", "data": {"brand": "Astroship", "copyright": "© 2026 Astroship.", "links": ["Оферта", "Политика", "Контакты"]}},
        ],
    },
    {
        "id": "stone-editorial",
        "name": "Stone — Редакционное агентство",
        "category": "Агентства и услуги",
        "tier": "pro",
        "description": "Спокойная дизайнерская тема в тёплых каменных тонах (по мотивам m6v3l9/astro-theme-stone).",
        "theme": {
            "primaryColor": "#57534e",
            "bgColor": "#f5f5f4",
            "surfaceColor": "#e7e5e4",
            "textColor": "#1c1917",
            "mutedColor": "#57534e",
            "fontFamily": "Georgia, serif",
            "borderRadius": "16px",
            "heroEffect": "none",
            "textEffect": "blur",
            "cardEffect": "spotlight",
            "microControls": "classic",
            "buttonEffect": "classic",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "STONE", "links": ["Подход", "Проекты", "Контакты"], "ctaText": "Написать"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Бренд-консалтинг",
                    "title": "Помогаем продуктам говорить с клиентами ясно и спокойно",
                    "subtitle": "Позиционирование, дизайн-системы и сайты без визуального шума.",
                    "primaryCta": "Обсудить проект",
                    "secondaryCta": "Наши работы",
                    "highlight": "Более 35 запусков за 4 года",
                },
            },
            {
                "id": "b3",
                "type": "testimonials",
                "data": {
                    "title": "Мнения клиентов",
                    "items": [
                        {"author": "Олег Морозов", "role": "Основатель ФинЛаб", "text": "После редизайна конверсия в заявку выросла с 1.8% до 3.4% без роста бюджета."},
                        {"author": "Елена Крылова", "role": "Директор по продукту", "text": "Чёткий процесс, понятные этапы и внимательная работа с текстом."},
                    ],
                },
            },
            {"id": "b4", "type": "footer", "data": {"brand": "STONE", "copyright": "© 2026 Stone Studio.", "links": ["Кейсы", "Telegram", "Почта"]}},
        ],
    },
    {
        "id": "ant-enterprise",
        "name": "Ant Motion — Корпоративная платформа",
        "category": "Технологии и SaaS",
        "tier": "pro",
        "description": "Технологичный корпоративный лендинг с WebGL-карточками (по мотивам ant-design/ant-design-landing).",
        "theme": {
            "primaryColor": "#1677ff",
            "bgColor": "#050a14",
            "surfaceColor": "#0f172a",
            "textColor": "#f8fafc",
            "mutedColor": "#94a3b8",
            "fontFamily": "Inter, system-ui, sans-serif",
            "borderRadius": "10px",
            "heroEffect": "aurora-particles",
            "textEffect": "blur",
            "cardEffect": "shader",
            "microControls": "rubber",
            "buttonEffect": "specular",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "ANT CLOUD", "links": ["Решения", "Безопасность", "Контакты"], "ctaText": "Демо"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Enterprise-платформа",
                    "title": "Надёжная облачная инфраструктура для крупных систем",
                    "subtitle": "Кластеры, мониторинг и автоматическое масштабирование под пиковые нагрузки.",
                    "primaryCta": "Запросить пилот",
                    "secondaryCta": "Архитектура",
                    "highlight": "Поддержка 24/7 с выделенным инженером",
                },
            },
            {
                "id": "b3",
                "type": "features",
                "data": {
                    "title": "Ключевые гарантии",
                    "subtitle": "Создано для отказоустойчивых сервисов",
                    "items": [
                        {"title": "SLA 99.99%", "description": "Геораспределённое резервирование в 3 дата-центрах."},
                        {"title": "Шифрование", "description": "Изолированные контуры и аудит действий."},
                        {"title": "Быстрая миграция", "description": "Перенесём текущие базы без остановки сервиса."},
                    ],
                },
            },
            {"id": "b4", "type": "footer", "data": {"brand": "ANT CLOUD", "copyright": "© 2026 Ant Cloud.", "links": ["SLA", "Документация", "Контакты"]}},
        ],
    },
    {
        "id": "next-starter-7ovr",
        "name": "MonoStart — Продуктовый минимализм",
        "category": "Технологии и SaaS",
        "tier": "free",
        "description": "Сверхчистый чёрно-белый лендинг с акцентом на скорость и структуру (по мотивам 7ovr/shadcn-next-starter).",
        "theme": {
            "primaryColor": "#3f3f46",
            "bgColor": "#09090b",
            "surfaceColor": "#18181b",
            "textColor": "#fafafa",
            "mutedColor": "#a1a1aa",
            "fontFamily": "'JetBrains Mono', ui-monospace, monospace",
            "borderRadius": "8px",
            "heroEffect": "particles",
            "textEffect": "blur",
            "cardEffect": "spotlight",
            "microControls": "rubber",
            "buttonEffect": "specular",
        },
        "blocks": [
            {"id": "b1", "type": "header", "data": {"brand": "MONO.DEV", "links": ["Стек", "Преимущества", "Старт"], "ctaText": "Начать"}},
            {
                "id": "b2",
                "type": "hero",
                "data": {
                    "badge": "Developer Ready",
                    "title": "Минимум лишнего. Максимум скорости загрузки.",
                    "subtitle": "Готовая база для запуска SaaS, API-сервиса или документации разработчика.",
                    "primaryCta": "Развернуть проект",
                    "secondaryCta": "Смотреть код",
                    "highlight": "100/100 в Lighthouse Performance",
                },
            },
            {
                "id": "b3",
                "type": "cta",
                "data": {"title": "Запустите первую версию сегодня", "subtitle": "Все блоки уже настроены под мобильные и десктопные экраны.", "ctaText": "Проведите для старта", "ctaMode": "slide"},
            },
            {"id": "b4", "type": "footer", "data": {"brand": "MONO.DEV", "copyright": "© 2026 MonoDev.", "links": ["GitHub", "Документация", "Почта"]}},
        ],
    },
    {
        "id": "restaurant-bistro",
        "name": "Solyanka Bistro — Ресторан и кухня",
        "category": "Кафе и рестораны",
        "tier": "free",
        "description": "Журнальный гастро-сайт с вкладками вечернего меню, историей шефа и бронированием столика.",
        "theme": {
            "primaryColor": "#9A3412",
            "bgColor": "#F6F0E4",
            "surfaceColor": "#FCF8F0",
            "textColor": "#231A15",
            "mutedColor": "#6B5B52",
            "borderColor": "rgba(35,26,21,0.14)",
            "fontFamily": "Inter, system-ui, sans-serif",
            "fontDisplay": "Playfair Display",
            "fontMono": "JetBrains Mono",
            "borderRadius": "10px",
            "heroEffect": "none",
            "cardEffect": "spotlight",
        },
        "blocks": _restaurant_tpl_blocks,
    },
    {
        "id": "yoga-studio",
        "name": "PRANA SPACE — Студия йоги и пилатеса",
        "category": "Спорт и фитнес",
        "tier": "free",
        "description": "Светлое воздушное пространство с расписанием классов, карточками направлений и записью на коврик.",
        "theme": {
            "primaryColor": "#4D7C0F",
            "bgColor": "#F7F5EF",
            "surfaceColor": "#FFFFFF",
            "textColor": "#1C2318",
            "mutedColor": "#5E6857",
            "borderColor": "rgba(28,35,24,0.14)",
            "fontFamily": "'Golos Text', Inter, sans-serif",
            "fontDisplay": "Cormorant Garamond",
            "fontMono": "JetBrains Mono",
            "borderRadius": "16px",
            "heroEffect": "none",
            "cardEffect": "spotlight",
        },
        "blocks": _yoga_tpl_blocks,
    },
    {
        "id": "auto-detailing",
        "name": "GARAGE 77 — Студия детейлинга",
        "category": "Услуги и авто",
        "tier": "free",
        "description": "Тёмный контрастный сайт с интерактивным калькулятором класса кузова и записью в бокс.",
        "theme": {
            "primaryColor": "#F97316",
            "bgColor": "#09090B",
            "surfaceColor": "#151519",
            "textColor": "#FAFAFA",
            "mutedColor": "#A1A1AA",
            "borderColor": "rgba(255,255,255,0.14)",
            "fontFamily": "Inter, system-ui, sans-serif",
            "fontDisplay": "Oswald",
            "fontMono": "JetBrains Mono",
            "borderRadius": "4px",
            "heroEffect": "none",
            "cardEffect": "shader",
        },
        "blocks": _auto_tpl_blocks,
    },
]
TEMPLATES.extend(build_tailblocks_templates())


def get_template_by_id(template_id: str) -> dict[str, Any] | None:
    for tpl in TEMPLATES:
        if tpl["id"] == template_id:
            return tpl
    return None
