"""Additional studio-grade HTML+Tailwind site blueprints for restaurant, yoga, education, auto, fashion, and agency niches."""

import html
from typing import Any


def _esc(val: Any) -> str:
    return html.escape(str(val or ""))


def build_restaurant_blocks(
    brand: str,
    city: str,
    photos: list[dict[str, str]],
    header_fn: Any,
    contact_footer_fn: Any,
) -> list[dict[str, Any]]:
    p0 = photos[0]["url"]
    p1 = photos[1]["url"] if len(photos) > 1 else p0
    p2 = photos[2]["url"] if len(photos) > 2 else p0

    hero_html = f"""
<section class="mx-auto max-w-6xl px-4 py-10 sm:px-6 sm:py-16">
  <div class="grid grid-cols-1 gap-8 md:grid-cols-12 md:items-center">
    <div class="md:col-span-6 space-y-5">
      <div class="font-mono inline-flex items-center gap-2 text-xs uppercase tracking-widest text-[var(--primary)]">
        <i data-lucide="utensils" class="h-3.5 w-3.5"></i> Бистро и открытая кухня · {_esc(city)}
      </div>
      <h1 class="font-display text-4xl sm:text-5xl lg:text-6xl font-bold leading-[1.03] text-[var(--text)]">
        Свежая паста, дровяная печь и сезонное меню на каждый вечер
      </h1>
      <p class="text-base leading-relaxed text-[var(--muted)]">
        {_esc(brand)} — ресторан с короткой картой блюд, собственной закваской для фокаччи и винами небольших семейных хозяйств.
      </p>
      <div class="flex flex-col sm:flex-row gap-3 pt-1">
        <a href="#sf-contact" data-sf-specular class="inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]">
          Забронировать стол
        </a>
        <a href="#sf-menu" class="inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-6 py-3.5 text-sm font-semibold">
          Смотреть меню
        </a>
      </div>
    </div>
    <div class="md:col-span-6 grid grid-cols-12 gap-3">
      <img src="{_esc(p0)}" alt="{_esc(photos[0]['alt'])}" class="col-span-8 h-64 sm:h-96 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
      <img src="{_esc(p1)}" alt="{_esc(photos[1]['alt'] if len(photos)>1 else '')}" class="col-span-4 h-64 sm:h-96 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
    </div>
  </div>
</section>""".strip()

    menu_html = """
<section id="sf-menu" class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 pb-8 border-b border-[var(--border)]">
    <div>
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Кухня сезона</div>
      <h2 class="font-display mt-2 text-3xl sm:text-4xl font-bold">Вечернее меню</h2>
    </div>
    <div class="inline-flex rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-1 text-xs font-semibold" id="rest-tabs">
      <button type="button" data-rtab="antipasti" class="rt-btn rounded-[calc(var(--radius)*0.7)] bg-[var(--primary)] text-[var(--on-primary)] px-4 py-2 transition">Закуски</button>
      <button type="button" data-rtab="pasta" class="rt-btn rounded-[calc(var(--radius)*0.7)] text-[var(--muted)] px-4 py-2 transition">Паста и горячее</button>
      <button type="button" data-rtab="desserts" class="rt-btn rounded-[calc(var(--radius)*0.7)] text-[var(--muted)] px-4 py-2 transition">Десерты</button>
    </div>
  </div>

  <div id="rest-panel-antipasti" class="rt-panel grid grid-cols-1 md:grid-cols-2 gap-x-12 border-b border-[var(--border)]">
    <div class="divide-y divide-[var(--border)]">
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold">Тартар из говядины с трюфельным айоли</div><div class="text-xs text-[var(--muted)] mt-0.5">Подаётся с горячей фокаччей на закваске · 180 г</div></div><span class="font-mono font-bold text-[var(--primary)] shrink-0">890 ₽</span></div>
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold">Буррата с печёным перцем и базиликом</div><div class="text-xs text-[var(--muted)] mt-0.5">Оливковое масло первого отжима, кедровый орех · 210 г</div></div><span class="font-mono font-bold text-[var(--primary)] shrink-0">760 ₽</span></div>
    </div>
    <div class="divide-y divide-[var(--border)] border-t md:border-t-0 border-[var(--border)]">
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold">Крудо из морского окуня с цитрусом</div><div class="text-xs text-[var(--muted)] mt-0.5">Сок красного апельсина и фенхель · 140 г</div></div><span class="font-mono font-bold text-[var(--primary)] shrink-0">940 ₽</span></div>
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold">Тёплые оливки Ночеллара и пармезан</div><div class="text-xs text-[var(--muted)] mt-0.5">Розмарин, цедра лимона, гриссини · 160 г</div></div><span class="font-mono font-bold text-[var(--primary)] shrink-0">540 ₽</span></div>
    </div>
  </div>

  <div id="rest-panel-pasta" class="rt-panel hidden grid grid-cols-1 md:grid-cols-2 gap-x-12 border-b border-[var(--border)]">
    <div class="divide-y divide-[var(--border)]">
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold">Тальятелле с белыми грибами</div><div class="text-xs text-[var(--muted)] mt-0.5">Домашняя яичная паста, тимьян, выдержанный пармезан</div></div><span class="font-mono font-bold text-[var(--primary)] shrink-0">980 ₽</span></div>
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold">Ригатони качо-э-пепе</div><div class="text-xs text-[var(--muted)] mt-0.5">Сырный крем Пекорино Романо и свежемолотый чёрный перец</div></div><span class="font-mono font-bold text-[var(--primary)] shrink-0">820 ₽</span></div>
    </div>
    <div class="divide-y divide-[var(--border)] border-t md:border-t-0 border-[var(--border)]">
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold">Лосось на гриле со спаржей</div><div class="text-xs text-[var(--muted)] mt-0.5">Лимонно-сливочный соус бер-блан · 240 г</div></div><span class="font-mono font-bold text-[var(--primary)] shrink-0">1 490 ₽</span></div>
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold">Римская пицца с прошутто и рукколой</div><div class="text-xs text-[var(--muted)] mt-0.5">Выдержка теста 48 часов, дровяная печь 430 °C</div></div><span class="font-mono font-bold text-[var(--primary)] shrink-0">1 050 ₽</span></div>
    </div>
  </div>

  <div id="rest-panel-desserts" class="rt-panel hidden grid grid-cols-1 md:grid-cols-2 gap-x-12 border-b border-[var(--border)]">
    <div class="divide-y divide-[var(--border)]">
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold">Классический тирамису на эспрессо</div><div class="text-xs text-[var(--muted)] mt-0.5">Савоярди, крем из маскарпоне и какао · 150 г</div></div><span class="font-mono font-bold text-[var(--primary)] shrink-0">520 ₽</span></div>
    </div>
    <div class="divide-y divide-[var(--border)] border-t md:border-t-0 border-[var(--border)]">
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold">Сицилийский канноли с рикоттой и фисташкой</div><div class="text-xs text-[var(--muted)] mt-0.5">Хрустящая трубочка и цукаты апельсина · 130 г</div></div><span class="font-mono font-bold text-[var(--primary)] shrink-0">490 ₽</span></div>
    </div>
  </div>
  <script>
    (function(){
      var btns=document.querySelectorAll('#rest-tabs .rt-btn');
      btns.forEach(function(b){
        b.addEventListener('click',function(){
          btns.forEach(function(x){ x.classList.remove('bg-[var(--primary)]','text-[var(--on-primary)]'); x.classList.add('text-[var(--muted)]'); });
          b.classList.add('bg-[var(--primary)]','text-[var(--on-primary)]'); b.classList.remove('text-[var(--muted)]');
          document.querySelectorAll('.rt-panel').forEach(function(p){ p.classList.add('hidden'); });
          var t=document.getElementById('rest-panel-'+b.getAttribute('data-rtab'));
          if(t) t.classList.remove('hidden');
        });
      });
    })();
  </script>
</section>""".strip()

    chef_html = f"""
<section id="sf-chef" class="mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-16">
  <div class="grid grid-cols-1 gap-8 md:grid-cols-12 md:items-center">
    <img src="{_esc(p2)}" alt="" class="md:col-span-5 h-64 sm:h-80 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
    <div class="md:col-span-7 md:pl-8 space-y-4">
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">О кухне</div>
      <blockquote class="font-display text-2xl sm:text-3xl font-bold leading-snug">«Мы замешиваем пасту дважды в день и печём хлеб только на живой закваске — остальное делает печь.»</blockquote>
      <p class="text-sm sm:text-base text-[var(--muted)]">С 12:00 до 16:00 подаём ланчи и свежую фокаччу, а вечером приглушаем свет и открываем винную комнату на 38 посадок.</p>
    </div>
  </div>
</section>""".strip()

    return [
        header_fn(brand, [("Меню", "#sf-menu"), ("О кухне", "#sf-chef"), ("Бронь", "#sf-contact")], "Забронировать"),
        {"id": "b2_hero", "type": "section", "data": {"name": "Первый экран ресторана", "category": "hero", "html": hero_html}},
        {"id": "b3_menu", "type": "section", "data": {"name": "Меню кухни с вкладками", "category": "gallery", "html": menu_html}},
        {"id": "b4_chef", "type": "section", "data": {"name": "История шефа и зала", "category": "testimonials", "html": chef_html}},
        contact_footer_fn(brand, "Бронирование столика", f"Ежедневно 12:00–23:30 в {_esc(city)}. Укажите количество гостей и удобное время.", "reserve@bistro.ru", "+7 (495) 740-18-20", f"{city}, ул. Солянка, 12", "Забронировать стол", ["Меню", "Винная карта", "Telegram"]),
    ]


def build_education_blocks(
    brand: str,
    prompt: str,
    photos: list[dict[str, str]],
    header_fn: Any,
    contact_footer_fn: Any,
) -> list[dict[str, Any]]:
    p0 = photos[0]["url"]
    p1 = photos[1]["url"] if len(photos) > 1 else p0
    topic_hint = prompt.strip()[:95]

    hero_html = f"""
<section class="relative overflow-hidden">
  <div data-sf-hero-canvas></div>
  <div class="relative z-10 mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-20 grid grid-cols-1 gap-10 md:grid-cols-12 md:items-center">
    <div class="md:col-span-7 space-y-5">
      <div class="font-mono inline-flex items-center gap-2 rounded-full border border-[var(--border)] bg-[var(--surface)] px-3.5 py-1 text-xs text-[var(--primary)]">
        Старт ближайшего потока · Группа до 18 человек
      </div>
      <h1 class="font-display text-3xl sm:text-5xl font-bold leading-[1.06] text-[var(--text)]">
        Практическое обучение с менторами и разбором реальных кейсов
      </h1>
      <p class="text-base leading-relaxed text-[var(--muted)]">
        Программа: {_esc(topic_hint)}. 80% практики, домашние задания с подробным видеоразбором от практикующих экспертов и готовые проекты в портфолио.
      </p>
      <div class="flex flex-col sm:flex-row gap-3 pt-1">
        <a href="#sf-contact" data-sf-specular class="inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]">
          Занять место на потоке
        </a>
        <a href="#sf-syllabus" class="inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-6 py-3.5 text-sm font-semibold">
          Программа по неделям
        </a>
      </div>
    </div>
    <div class="md:col-span-5">
      <div class="overflow-hidden rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-3">
        <img src="{_esc(p0)}" alt="{_esc(photos[0]['alt'])}" class="h-64 sm:h-80 w-full rounded-[calc(var(--radius)*0.7)] object-cover" />
        <div class="mt-3 grid grid-cols-2 gap-2 text-xs">
          <div class="rounded-[calc(var(--radius)*0.5)] border border-[var(--border)] bg-[var(--bg)] p-3"><div class="font-mono font-bold text-[var(--primary)]">10 недель</div><div class="text-[var(--muted)]">Живые воркшопы</div></div>
          <div class="rounded-[calc(var(--radius)*0.5)] border border-[var(--border)] bg-[var(--bg)] p-3"><div class="font-mono font-bold text-[var(--primary)]">3 кейса</div><div class="text-[var(--muted)]">В ваше портфолио</div></div>
        </div>
      </div>
    </div>
  </div>
</section>""".strip()

    syllabus_html = f"""
<section id="sf-syllabus" class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="grid grid-cols-1 gap-8 md:grid-cols-12">
    <div class="md:col-span-5 md:sticky md:top-24 self-start space-y-4">
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Программа</div>
      <h2 class="font-display text-3xl sm:text-4xl font-bold">Четыре модуля от фундамента до финальной защиты</h2>
      <p class="text-sm text-[var(--muted)] leading-relaxed">Уроки в записи открываются по понедельникам, в четверг проводим общий созвон с разбором ошибок.</p>
      <img src="{_esc(p1)}" alt="" class="hidden md:block h-44 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
    </div>
    <div class="md:col-span-7 space-y-3">
      <details open class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5"><summary class="cursor-pointer font-semibold flex justify-between"><span>Модуль 01 · Фундамент и инструменты</span><span class="font-mono text-xs text-[var(--primary)]">Недели 1–2</span></summary><p class="mt-2 text-sm text-[var(--muted)]">Разбор базы, настройка рабочего окружения и первый небольшой мини-проект под проверку куратора.</p></details>
      <details class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5"><summary class="cursor-pointer font-semibold flex justify-between"><span>Модуль 02 · Архитектура задач</span><span class="font-mono text-xs text-[var(--primary)]">Недели 3–5</span></summary><p class="mt-2 text-sm text-[var(--muted)]">Работа на реальных брифах, типичные ошибки новичков и ревью кода/макетов в группе.</p></details>
      <details class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5"><summary class="cursor-pointer font-semibold flex justify-between"><span>Модуль 03 · Продвинутая практика</span><span class="font-mono text-xs text-[var(--primary)]">Недели 6–8</span></summary><p class="mt-2 text-sm text-[var(--muted)]">Оптимизация скорости, командный формат работы и сборка второго крупного проекта.</p></details>
      <details class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5"><summary class="cursor-pointer font-semibold flex justify-between"><span>Модуль 04 · Защита и карьерный трек</span><span class="font-mono text-xs text-[var(--primary)]">Недели 9–10</span></summary><p class="mt-2 text-sm text-[var(--muted)]">Оформление портфолио, тренировочные собеседования и прямой фидбэк от руководителя курса.</p></details>
    </div>
  </div>
</section>""".strip()

    pricing_html = """
<section id="sf-pricing" class="border-t border-[var(--border)] mx-auto max-w-5xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="text-center max-w-xl mx-auto mb-10">
    <h2 class="font-display text-3xl sm:text-4xl font-bold">Форматы участия</h2>
    <p class="mt-2 text-sm text-[var(--muted)]">Доступна беспроцентная рассрочка на 6 месяцев и оплата от компании</p>
  </div>
  <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
    <div class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-7 flex flex-col justify-between">
      <div><h3 class="text-xl font-bold">Базовый поток</h3><div class="font-display mt-3 text-4xl font-bold">24 900 ₽</div><ul class="mt-5 space-y-2.5 text-sm text-[var(--muted)]"><li>✓ Доступ ко всем урокам навсегда</li><li>✓ Общий чат с сокурсниками</li><li>✓ Проверка 6 домашних заданий</li></ul></div>
      <a href="#sf-contact" class="mt-7 block text-center rounded-[var(--radius)] border border-[var(--border)] py-3 text-sm font-semibold">Выбрать базовый</a>
    </div>
    <div data-sf-shader class="rounded-[var(--radius)] border-2 border-[var(--primary)] bg-[var(--surface)] p-7 flex flex-col justify-between">
      <div><div class="flex justify-between items-center"><h3 class="text-xl font-bold">С личным ментором</h3><span class="rounded-full bg-[var(--primary)] px-2.5 py-0.5 text-[11px] font-bold text-[var(--on-primary)]">Популярный</span></div><div class="font-display mt-3 text-4xl font-bold">39 900 ₽</div><ul class="mt-5 space-y-2.5 text-sm"><li>✓ Личный ментор и созвоны раз в неделю</li><li>✓ Разбор всех работ в видео-формате</li><li>✓ Помощь с резюме и портфолио</li></ul></div>
      <a href="#sf-contact" data-sf-specular class="mt-7 block text-center rounded-[var(--radius)] bg-[var(--primary)] py-3 text-sm font-semibold text-[var(--on-primary)]">Занять место</a>
    </div>
  </div>
</section>""".strip()

    return [
        header_fn(brand, [("Программа", "#sf-syllabus"), ("Тарифы", "#sf-pricing"), ("Запись", "#sf-contact")], "Записаться"),
        {"id": "b2_hero", "type": "section", "data": {"name": "Первый экран курса", "category": "hero", "html": hero_html}},
        {"id": "b3_syllabus", "type": "section", "data": {"name": "Программа по неделям", "category": "features", "html": syllabus_html}},
        {"id": "b4_pricing", "type": "section", "data": {"name": "Форматы обучения", "category": "pricing", "html": pricing_html}},
        contact_footer_fn(brand, "Задайте вопрос куратору курса", "Отправим подробный PDF с программой и поможем подобрать тариф под ваш уровень.", "study@school.ru", "+7 (495) 310-77-19", "Онлайн / Москва", "Получить программу", ["Программа", "Оферта", "Telegram"]),
    ]


def build_yoga_blocks(
    brand: str,
    city: str,
    photos: list[dict[str, str]],
    header_fn: Any,
    contact_footer_fn: Any,
) -> list[dict[str, Any]]:
    p0 = photos[0]["url"]
    p1 = photos[1]["url"] if len(photos) > 1 else p0
    p2 = photos[2]["url"] if len(photos) > 2 else p0

    hero_html = f"""
<section class="mx-auto max-w-6xl px-4 py-10 sm:px-6 sm:py-16">
  <div class="border-b border-[var(--border)] pb-3 font-mono text-xs uppercase tracking-widest text-[var(--primary)] flex justify-between">
    <span>Студия йоги и пилатеса · {_esc(city)}</span><span>Утренние и вечерние классы с 07:30</span>
  </div>
  <div class="mt-8 grid grid-cols-1 gap-8 md:grid-cols-12 md:items-center">
    <div class="md:col-span-6 space-y-5">
      <h1 class="font-display text-4xl sm:text-5xl font-bold leading-[1.06] text-[var(--text)]">
        Спокойная практика без перегруза, шума и гонки за гибкостью
      </h1>
      <p class="text-base leading-relaxed text-[var(--muted)]">
        {_esc(brand)} — залы с панорамными окнами и живыми растениями. Малые группы до 12 человек: хатха, виньяса, здоровый позвоночник и дыхательные практики.
      </p>
      <div class="flex flex-col sm:flex-row gap-3 pt-1">
        <a href="#sf-contact" data-sf-specular class="inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]">Пробное занятие · 750 ₽</a>
        <a href="#sf-classes" class="inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-6 py-3.5 text-sm font-semibold">Направления</a>
      </div>
    </div>
    <div class="md:col-span-6 grid grid-cols-2 gap-3">
      <img src="{_esc(p0)}" alt="{_esc(photos[0]['alt'])}" class="col-span-2 h-56 sm:h-72 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
      <img src="{_esc(p1)}" alt="" class="h-36 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
      <img src="{_esc(p2)}" alt="" class="h-36 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
    </div>
  </div>
</section>""".strip()

    classes_html = """
<section id="sf-classes" class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="mb-8"><div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Классы</div><h2 class="font-display mt-1 text-3xl sm:text-4xl font-bold">Основные направления</h2></div>
  <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
    <div data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6"><div class="font-mono text-xs text-[var(--primary)]">ПН / СР / ПТ · 08:00 и 19:00</div><h3 class="font-display mt-2 text-2xl font-bold">Хатха-йога для всех уровней</h3><p class="mt-2 text-sm text-[var(--muted)]">Плавная работа со спиной, осанкой и суставами без сложных асан с первого дня.</p></div>
    <div data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6"><div class="font-mono text-xs text-[var(--primary)]">ВТ / ЧТ · 18:30 и 20:00</div><h3 class="font-display mt-2 text-2xl font-bold">Виньяса-флоу</h3><p class="mt-2 text-sm text-[var(--muted)]">Динамичные связки движений в ритме дыхания, укрепляющие кор и баланс.</p></div>
    <div data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6"><div class="font-mono text-xs text-[var(--primary)]">СБ / ВС · 10:30</div><h3 class="font-display mt-2 text-2xl font-bold">Пилатес + мягкая растяжка</h3><p class="mt-2 text-sm text-[var(--muted)]">Осознанная нагрузка на глубокие мышцы и восстановление после сидячей недели.</p></div>
  </div>
</section>""".strip()

    return [
        header_fn(brand, [("Классы", "#sf-classes"), ("Запись", "#sf-contact")], "Пробный визит"),
        {"id": "b2_hero", "type": "section", "data": {"name": "Первый экран йоги", "category": "hero", "html": hero_html}},
        {"id": "b3_classes", "type": "section", "data": {"name": "Направления и время", "category": "features", "html": classes_html}},
        contact_footer_fn(brand, "Запишитесь на коврик", f"Все коврики Manduka, пледы и травяной чай уже ждут вас в студии ({city}).", "om@yogastudio.ru", "+7 (495) 480-11-32", f"{city}, тихий переулок, 7", "Забронировать место", ["Классы", "Абонементы", "Telegram"]),
    ]


def build_auto_blocks(
    brand: str,
    city: str,
    photos: list[dict[str, str]],
    header_fn: Any,
    contact_footer_fn: Any,
) -> list[dict[str, Any]]:
    p0 = photos[0]["url"]
    p1 = photos[1]["url"] if len(photos) > 1 else p0

    hero_html = f"""
<section class="mx-auto max-w-6xl px-4 py-10 sm:px-6 sm:py-16">
  <div class="grid grid-cols-1 gap-8 md:grid-cols-12 md:items-center">
    <div class="md:col-span-6 space-y-5">
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Детейлинг и защита кузова · {_esc(city)}</div>
      <h1 class="font-display text-4xl sm:text-6xl font-bold uppercase leading-[0.98] text-[var(--text)]">
        Возвращаем глубокий блеск и защищаем кузов на годы
      </h1>
      <p class="text-base text-[var(--muted)] leading-relaxed">
        {_esc(brand)} — закрытый чистый бокс с постановочным светом, полиуретановыми плёнками XPEL/Llumar и фотоотчётом каждого этапа в Telegram.
      </p>
      <div class="flex flex-col sm:flex-row gap-3 pt-1">
        <a href="#sf-calc" data-sf-specular class="inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-bold uppercase text-[var(--on-primary)]">Рассчитать стоимость</a>
        <a href="#sf-contact" class="inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-6 py-3.5 text-sm font-bold uppercase">Запись в бокс</a>
      </div>
    </div>
    <div class="md:col-span-6">
      <img src="{_esc(p0)}" alt="{_esc(photos[0]['alt'])}" class="h-64 sm:h-96 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
    </div>
  </div>
</section>""".strip()

    calc_html = f"""
<section id="sf-calc" class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="grid grid-cols-1 gap-8 md:grid-cols-12 items-start">
    <div class="md:col-span-7 space-y-5">
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Калькулятор работ</div>
      <h2 class="font-display text-3xl sm:text-4xl font-bold uppercase">Ориентир цены за 10 секунд</h2>
      <div class="flex flex-wrap gap-2" id="auto-class">
        <button type="button" data-k="1" class="ac-btn rounded-[var(--radius)] bg-[var(--primary)] text-[var(--on-primary)] px-4 py-2 text-xs font-bold uppercase">Седан / Купе</button>
        <button type="button" data-k="1.2" class="ac-btn rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-4 py-2 text-xs font-bold uppercase">Кроссовер</button>
        <button type="button" data-k="1.4" class="ac-btn rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-4 py-2 text-xs font-bold uppercase">Внедорожник</button>
      </div>
      <div class="divide-y divide-[var(--border)] border-y border-[var(--border)]">
        <div class="flex items-center justify-between py-4"><div><div class="font-semibold">Восстановительная полировка в 2 фазы</div><div class="text-xs text-[var(--muted)]">Убираем до 90% паутинки и затёртостей · 1 день</div></div><span class="font-mono font-bold text-[var(--primary)] aprice" data-b="18000">18 000 ₽</span></div>
        <div class="flex items-center justify-between py-4"><div><div class="font-semibold">Керамическое покрытие 9H (2 слоя)</div><div class="text-xs text-[var(--muted)]">Гидрофоб и защита от реагентов · 2 дня</div></div><span class="font-mono font-bold text-[var(--primary)] aprice" data-b="24000">24 000 ₽</span></div>
        <div class="flex items-center justify-between py-4"><div><div class="font-semibold">Зона риска полиуретаном</div><div class="text-xs text-[var(--muted)]">Бампер, капот, фары, стойки, зеркала · 2 дня</div></div><span class="font-mono font-bold text-[var(--primary)] aprice" data-b="65000">65 000 ₽</span></div>
      </div>
    </div>
    <div class="md:col-span-5 rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5 space-y-3">
      <img src="{_esc(p1)}" alt="" class="h-52 w-full rounded-[var(--radius)] object-cover" />
      <div class="font-mono text-xs text-[var(--primary)]">ГАРАНТИЯ ДО 5 ЛЕТ ПО ДОГОВОРУ</div>
      <p class="text-sm text-[var(--muted)]">Все лекала режем на плоттере без касания ножом лака вашего автомобиля.</p>
    </div>
  </div>
  <script>
    (function(){{
      var btns=document.querySelectorAll('#auto-class .ac-btn');
      btns.forEach(function(b){{
        b.addEventListener('click',function(){{
          btns.forEach(function(x){{ x.classList.remove('bg-[var(--primary)]','text-[var(--on-primary)]'); x.classList.add('border','border-[var(--border)]','bg-[var(--surface)]'); }});
          b.classList.add('bg-[var(--primary)]','text-[var(--on-primary)]'); b.classList.remove('border','border-[var(--border)]','bg-[var(--surface)]');
          var k=parseFloat(b.getAttribute('data-k')||'1');
          document.querySelectorAll('.aprice').forEach(function(p){{
            var v=Math.round((parseInt(p.getAttribute('data-b')||'0',10)*k)/500)*500;
            p.textContent=v.toLocaleString('ru-RU')+' ₽';
          }});
        }});
      }});
    }})();
  </script>
</section>""".strip()

    return [
        header_fn(brand, [("Калькулятор", "#sf-calc"), ("Контакты", "#sf-contact")], "Оценить кузов"),
        {"id": "b2_hero", "type": "section", "data": {"name": "Первый экран детейлинга", "category": "hero", "html": hero_html}},
        {"id": "b3_calc", "type": "section", "data": {"name": "Калькулятор и пакеты", "category": "pricing", "html": calc_html}},
        contact_footer_fn(brand, "Запишитесь на осмотр кузова", f"Ждём вас в боксе ({city}). Точный осмотр при студийном свете за 15 минут бесплатно.", "box@detailing.ru", "+7 (495) 990-14-05", f"{city}, ул. Автозаводская, 21", "Записаться в бокс", ["Услуги", "Гарантия", "Telegram"]),
    ]


def build_fashion_blocks(
    brand: str,
    photos: list[dict[str, str]],
    header_fn: Any,
    contact_footer_fn: Any,
) -> list[dict[str, Any]]:
    p0 = photos[0]["url"]
    p1 = photos[1]["url"] if len(photos) > 1 else p0
    p2 = photos[2]["url"] if len(photos) > 2 else p0

    hero_html = f"""
<section class="mx-auto max-w-6xl px-4 py-10 sm:px-6 sm:py-16">
  <div class="grid grid-cols-1 gap-8 md:grid-cols-12 md:items-center">
    <div class="md:col-span-6 space-y-5">
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Новая капсула · Доставка по РФ 2–4 дня</div>
      <h1 class="font-display text-4xl sm:text-5xl font-bold leading-[1.06] text-[var(--text)]">
        Базовый гардероб из плотного хлопка и мериноса
      </h1>
      <p class="text-base text-[var(--muted)] leading-relaxed">
        {_esc(brand)} отшивает небольшие капсулы в собственной мастерской: точные лекала, натуральные ткани 480 г/м² и бесплатная примерка перед оплатой.
      </p>
      <a href="#sf-lookbook" data-sf-specular class="inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]">Смотреть коллекцию</a>
    </div>
    <div class="md:col-span-6">
      <img src="{_esc(p0)}" alt="{_esc(photos[0]['alt'])}" class="h-72 sm:h-[420px] w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
    </div>
  </div>
</section>""".strip()

    lookbook_html = f"""
<section id="sf-lookbook" class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 mb-10">
    <h2 class="font-display text-3xl sm:text-4xl font-bold">Вещи из текущей поставки</h2>
    <span class="font-mono text-xs text-[var(--muted)]">Бесплатная доставка от 7 000 ₽</span>
  </div>
  <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
    <article class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] overflow-hidden"><img src="{_esc(p0)}" alt="" class="h-60 w-full object-cover"><div class="p-5 flex justify-between items-baseline"><div><h3 class="font-semibold">Тренч Classic Twill</h3><p class="text-xs text-[var(--muted)]">Хлопок с пропиткой · XS–L</p></div><span class="font-mono font-bold text-[var(--primary)]">14 900 ₽</span></div></article>
    <article class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] overflow-hidden"><img src="{_esc(p1)}" alt="" class="h-60 w-full object-cover"><div class="p-5 flex justify-between items-baseline"><div><h3 class="font-semibold">Худи Heavy 480</h3><p class="text-xs text-[var(--muted)]">Петля без начёса · S–XL</p></div><span class="font-mono font-bold text-[var(--primary)]">6 900 ₽</span></div></article>
    <article class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] overflow-hidden"><img src="{_esc(p2)}" alt="" class="h-60 w-full object-cover"><div class="p-5 flex justify-between items-baseline"><div><h3 class="font-semibold">Рубашка изо льна</h3><p class="text-xs text-[var(--muted)]">Умягчённый белорусский лён</p></div><span class="font-mono font-bold text-[var(--primary)]">5 400 ₽</span></div></article>
  </div>
</section>""".strip()

    return [
        header_fn(brand, [("Коллекция", "#sf-lookbook"), ("Контакты", "#sf-contact")], "Оформить заказ"),
        {"id": "b2_hero", "type": "section", "data": {"name": "Лукбук Hero", "category": "hero", "html": hero_html}},
        {"id": "b3_lookbook", "type": "section", "data": {"name": "Каталог коллекции", "category": "gallery", "html": lookbook_html}},
        contact_footer_fn(brand, "Закажите примерку или подбор размера", "Напишите ваши параметры роста — менеджер подскажет посадку и оформит доставку СДЭК.", "shop@brand.ru", "+7 (495) 680-33-15", "Москва, шоурум на Столешниковом", "Оформить заявку", ["Доставка", "Возврат", "Telegram"]),
    ]
