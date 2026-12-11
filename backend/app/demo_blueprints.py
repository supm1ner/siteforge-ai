"""Studio-grade responsive HTML+Tailwind site blueprints for demo mode and showcase templates."""

import html
import re
from typing import Any

from .demo_blueprints_extra import (
    build_auto_blocks,
    build_education_blocks,
    build_fashion_blocks,
    build_restaurant_blocks,
    build_yoga_blocks,
)
from .design_direction import draw_design_direction
from .media_library import get_fallback_photos


def _esc(val: Any) -> str:
    return html.escape(str(val or ""))


def _header_block(brand: str, links: list[tuple[str, str]], cta_text: str, cta_href: str = "#sf-contact") -> dict[str, Any]:
    nav_links = "".join(
        f'<a href="{_esc(href)}" class="text-sm text-[var(--muted)] hover:text-[var(--text)] transition-colors">{_esc(label)}</a>'
        for label, href in links
    )
    mob_links = "".join(
        f'<a href="{_esc(href)}" class="block py-2.5 text-base font-medium border-b border-[var(--border)]">{_esc(label)}</a>'
        for label, href in links
    )
    uid = f"nav_{abs(hash(brand)) % 9999}"
    section_html = f"""
<header class="sticky top-0 z-40 border-b border-[var(--border)] bg-[var(--bg)]/90 backdrop-blur-md">
  <div class="mx-auto flex max-w-6xl items-center justify-between gap-4 px-4 py-3.5 sm:px-6">
    <a href="#" class="font-display min-w-0 truncate text-lg sm:text-xl font-bold tracking-tight text-[var(--text)]">{_esc(brand)}</a>
    <nav class="hidden md:flex items-center gap-7">{nav_links}</nav>
    <div class="flex items-center gap-2.5">
      <a href="{_esc(cta_href)}" data-sf-specular class="inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-4 py-2 text-xs sm:text-sm font-semibold text-[var(--on-primary)] transition hover:opacity-90 whitespace-nowrap">{_esc(cta_text)}</a>
      <button type="button" data-sf-menu-btn="{uid}" aria-label="Меню" class="inline-flex md:hidden h-9 w-9 items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] text-[var(--text)]">
        <i data-lucide="menu" class="h-4 w-4"></i>
      </button>
    </div>
  </div>
  <div id="{uid}" class="hidden md:hidden border-t border-[var(--border)] bg-[var(--bg)] px-4 py-3 space-y-1">
    {mob_links}
  </div>
</header>""".strip()
    return {
        "id": "b1_header",
        "type": "section",
        "data": {"name": "Шапка и навигация", "category": "header", "html": section_html},
    }


def _contact_footer_block(
    brand: str,
    title: str,
    subtitle: str,
    email: str,
    phone: str,
    address: str,
    button_text: str,
    footer_links: list[str],
) -> dict[str, Any]:
    links_html = "".join(f'<a href="#sf-contact" class="hover:text-[var(--text)] transition-colors">{_esc(l)}</a>' for l in footer_links)
    section_html = f"""
<div id="sf-contact" class="border-t border-[var(--border)] bg-[var(--surface)]/50">
  <section class="mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
    <div class="grid grid-cols-1 gap-10 md:grid-cols-12 md:items-start">
      <div class="md:col-span-5">
        <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)] mb-3">Контакты</div>
        <h2 class="font-display text-3xl sm:text-4xl font-bold leading-tight text-[var(--text)]">{_esc(title)}</h2>
        <p class="mt-3 text-sm sm:text-base leading-relaxed text-[var(--muted)]">{_esc(subtitle)}</p>
        <div class="mt-7 space-y-3 text-sm border-t border-[var(--border)] pt-6">
          <div class="flex items-center gap-3"><i data-lucide="phone" class="h-4 w-4 text-[var(--primary)] shrink-0"></i><span>{_esc(phone)}</span></div>
          <div class="flex items-center gap-3"><i data-lucide="mail" class="h-4 w-4 text-[var(--primary)] shrink-0"></i><span>{_esc(email)}</span></div>
          <div class="flex items-center gap-3"><i data-lucide="map-pin" class="h-4 w-4 text-[var(--primary)] shrink-0"></i><span>{_esc(address)}</span></div>
        </div>
      </div>
      <form class="md:col-span-7 rounded-[var(--radius)] border border-[var(--border)] bg-[var(--bg)] p-6 sm:p-8 space-y-4" onsubmit="event.preventDefault(); const b=this.querySelector('button[type=submit]'); b.innerText='Заявка принята! Скоро напишем'; b.disabled=true;">
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label class="block text-xs font-medium text-[var(--muted)] mb-1.5">Ваше имя</label>
            <input type="text" required placeholder="Иван Петров" class="w-full rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-3.5 py-2.5 text-sm text-[var(--text)] placeholder:text-[var(--muted)]/60 outline-none focus:border-[var(--primary)]" />
          </div>
          <div>
            <label class="block text-xs font-medium text-[var(--muted)] mb-1.5">Телефон или Telegram</label>
            <input type="text" required placeholder="+7 (999) 000-00-00" class="w-full rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-3.5 py-2.5 text-sm text-[var(--text)] placeholder:text-[var(--muted)]/60 outline-none focus:border-[var(--primary)]" />
          </div>
        </div>
        <div>
          <label class="block text-xs font-medium text-[var(--muted)] mb-1.5">Комментарий</label>
          <textarea rows="2" placeholder="Удобное время или короткий вопрос" class="w-full rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-3.5 py-2.5 text-sm text-[var(--text)] placeholder:text-[var(--muted)]/60 outline-none focus:border-[var(--primary)]"></textarea>
        </div>
        <button type="submit" data-sf-specular class="w-full rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)] transition hover:opacity-90">{_esc(button_text)}</button>
      </form>
    </div>
  </section>
  <footer class="border-t border-[var(--border)]">
    <div class="mx-auto flex max-w-6xl flex-col sm:flex-row items-center justify-between gap-4 px-4 py-6 sm:px-6 text-xs sm:text-sm text-[var(--muted)]">
      <span class="font-display font-bold text-[var(--text)]">{_esc(brand)}</span>
      <span>© 2026 {_esc(brand)}</span>
      <div class="flex flex-wrap gap-5">{links_html}</div>
    </div>
  </footer>
</div>""".strip()
    return {
        "id": "b6_contact_footer",
        "type": "section",
        "data": {"name": "Запись, контакты и подвал", "category": "footer", "html": section_html},
    }


def _coffee_blueprint(brand: str, photos: list[dict[str, str]], theme: dict[str, Any]) -> list[dict[str, Any]]:
    p0 = photos[0]["url"]
    p1 = photos[1]["url"] if len(photos) > 1 else p0
    p2 = photos[2]["url"] if len(photos) > 2 else p0

    hero_html = f"""
<section class="relative overflow-hidden mx-auto max-w-6xl px-4 py-10 sm:px-6 sm:py-16">
  <div class="grid grid-cols-1 gap-8 md:grid-cols-12 md:items-center">
    <div class="md:col-span-6 space-y-5">
      <div class="font-mono inline-flex items-center gap-2 text-xs uppercase tracking-widest text-[var(--primary)]">
        <i data-lucide="clock" class="h-3.5 w-3.5"></i> Ежедневно 08:00 – 22:00 · Покровка, 19
      </div>
      <h1 class="font-display text-4xl sm:text-5xl lg:text-6xl font-bold leading-[1.03] tracking-tight text-[var(--text)]">
        Свежая обжарка и слоёная выпечка к восьми утра
      </h1>
      <p class="max-w-lg text-base sm:text-lg leading-relaxed text-[var(--muted)]">
        Варим чистый фильтр на мытой Эфиопии и натуральной Колумбии. Выпекаем миндальные круассаны на фермерском сливочном масле каждые два часа.
      </p>
      <div class="flex flex-col sm:flex-row gap-3 pt-2">
        <a href="#sf-menu" data-sf-specular class="inline-flex items-center justify-center gap-2 rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]">
          Смотреть меню <i data-lucide="arrow-down" class="h-4 w-4"></i>
        </a>
        <a href="#sf-contact" class="inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-6 py-3.5 text-sm font-semibold text-[var(--text)]">
          Забронировать стол
        </a>
      </div>
    </div>
    <div class="md:col-span-6">
      <div class="relative overflow-hidden rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-3">
        <img src="{_esc(p0)}" alt="{_esc(photos[0]['alt'])}" class="h-64 sm:h-80 md:h-[420px] w-full rounded-[calc(var(--radius)*0.7)] object-cover" />
        <div class="mt-3 flex flex-wrap items-center justify-between gap-2 px-2 pb-1 text-xs">
          <span class="font-medium text-[var(--text)]">В свою кружку — скидка 15% весь день</span>
          <span class="font-mono text-[var(--primary)] font-semibold">Тихий зал · 2 этаж</span>
        </div>
      </div>
    </div>
  </div>
</section>""".strip()

    menu_html = """
<section id="sf-menu" class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 pb-8 border-b border-[var(--border)]">
    <div>
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Карта бара и пекарни</div>
      <h2 class="font-display mt-2 text-3xl sm:text-4xl font-bold text-[var(--text)]">Сегодня в кофейне</h2>
    </div>
    <div class="inline-flex rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-1 text-xs font-semibold" id="cafe-tabs">
      <button type="button" data-tab="coffee" class="cafe-tab rounded-[calc(var(--radius)*0.7)] bg-[var(--primary)] text-[var(--on-primary)] px-4 py-2 transition">Кофе и матча</button>
      <button type="button" data-tab="pastry" class="cafe-tab rounded-[calc(var(--radius)*0.7)] text-[var(--muted)] px-4 py-2 transition">Выпечка</button>
      <button type="button" data-tab="breakfast" class="cafe-tab rounded-[calc(var(--radius)*0.7)] text-[var(--muted)] px-4 py-2 transition">Завтраки</button>
    </div>
  </div>

  <div id="cafe-panel-coffee" class="cafe-panel grid grid-cols-1 md:grid-cols-2 gap-x-12 divide-y md:divide-y-0 border-b border-[var(--border)]">
    <div class="divide-y divide-[var(--border)]">
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Фильтр Эфиопия Гуджи</div><div class="text-xs text-[var(--muted)] mt-0.5">Бергамот, жёлтый персик, жасмин · 250 мл</div></div><span class="font-mono text-base font-bold text-[var(--primary)] shrink-0">270 ₽</span></div>
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Воронка V60 Колумбия Хьюила</div><div class="text-xs text-[var(--muted)] mt-0.5">Маракуйя, тростниковый сахар · 300 мл</div></div><span class="font-mono text-base font-bold text-[var(--primary)] shrink-0">350 ₽</span></div>
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Двойной флэт уайт</div><div class="text-xs text-[var(--muted)] mt-0.5">Бразилия Можиана + овсяное или фермерское молоко</div></div><span class="font-mono text-base font-bold text-[var(--primary)] shrink-0">310 ₽</span></div>
    </div>
    <div class="divide-y divide-[var(--border)] border-t md:border-t-0 border-[var(--border)]">
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Пряный раф с кардамоном</div><div class="text-xs text-[var(--muted)] mt-0.5">Сливки 11%, натуральная ваниль, цедра апельсина</div></div><span class="font-mono text-base font-bold text-[var(--primary)] shrink-0">340 ₽</span></div>
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Церемониальная матча латте</div><div class="text-xs text-[var(--muted)] mt-0.5">Сорт Удзи первого сбора, миндальное молоко</div></div><span class="font-mono text-base font-bold text-[var(--primary)] shrink-0">360 ₽</span></div>
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Эспрессо-тоник с грейпфрутом</div><div class="text-xs text-[var(--muted)] mt-0.5">Двойной шот на кенийском лоте, розмарин</div></div><span class="font-mono text-base font-bold text-[var(--primary)] shrink-0">330 ₽</span></div>
    </div>
  </div>

  <div id="cafe-panel-pastry" class="cafe-panel hidden grid grid-cols-1 md:grid-cols-2 gap-x-12 border-b border-[var(--border)]">
    <div class="divide-y divide-[var(--border)]">
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Миндальный круассан</div><div class="text-xs text-[var(--muted)] mt-0.5">Слоёное тесто 82,5% масло, франжипан</div></div><span class="font-mono text-base font-bold text-[var(--primary)] shrink-0">310 ₽</span></div>
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Бриошь с фисташковым кремом</div><div class="text-xs text-[var(--muted)] mt-0.5">Заварной крем на иранской фисташке и малина</div></div><span class="font-mono text-base font-bold text-[var(--primary)] shrink-0">340 ₽</span></div>
    </div>
    <div class="divide-y divide-[var(--border)] border-t md:border-t-0 border-[var(--border)]">
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Канеле с бурбонской ванилью</div><div class="text-xs text-[var(--muted)] mt-0.5">Хрустящая карамелизованная корочка, нежный центр</div></div><span class="font-mono text-base font-bold text-[var(--primary)] shrink-0">220 ₽</span></div>
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Синнабон с пеканом и кардамоном</div><div class="text-xs text-[var(--muted)] mt-0.5">Тёплая глазурь из маскарпоне</div></div><span class="font-mono text-base font-bold text-[var(--primary)] shrink-0">290 ₽</span></div>
    </div>
  </div>

  <div id="cafe-panel-breakfast" class="cafe-panel hidden grid grid-cols-1 md:grid-cols-2 gap-x-12 border-b border-[var(--border)]">
    <div class="divide-y divide-[var(--border)]">
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Бриошь с лососем и пашот</div><div class="text-xs text-[var(--muted)] mt-0.5">Авокадо-крем, слайсы редиса, голландский соус</div></div><span class="font-mono text-base font-bold text-[var(--primary)] shrink-0">640 ₽</span></div>
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Сырники из фермерского творога</div><div class="text-xs text-[var(--muted)] mt-0.5">Солёная карамель и сезонные ягоды</div></div><span class="font-mono text-base font-bold text-[var(--primary)] shrink-0">490 ₽</span></div>
    </div>
    <div class="divide-y divide-[var(--border)] border-t md:border-t-0 border-[var(--border)]">
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Зелёный боул с киноа</div><div class="text-xs text-[var(--muted)] mt-0.5">Запечённая тыква, хумус, семечки и яйцо 6 минут</div></div><span class="font-mono text-base font-bold text-[var(--primary)] shrink-0">560 ₽</span></div>
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Овсянка на миндальном с печёной грушей</div><div class="text-xs text-[var(--muted)] mt-0.5">Грецкий орех, тимьян и мёд</div></div><span class="font-mono text-base font-bold text-[var(--primary)] shrink-0">420 ₽</span></div>
    </div>
  </div>
  <script>
    (function(){
      var btns = document.querySelectorAll('#cafe-tabs .cafe-tab');
      btns.forEach(function(btn){
        btn.addEventListener('click', function(){
          btns.forEach(function(b){ b.classList.remove('bg-[var(--primary)]','text-[var(--on-primary)]'); b.classList.add('text-[var(--muted)]'); });
          btn.classList.add('bg-[var(--primary)]','text-[var(--on-primary)]'); btn.classList.remove('text-[var(--muted)]');
          document.querySelectorAll('.cafe-panel').forEach(function(p){ p.classList.add('hidden'); });
          var target = document.getElementById('cafe-panel-' + btn.getAttribute('data-tab'));
          if (target) target.classList.remove('hidden');
        });
      });
    })();
  </script>
</section>""".strip()

    story_html = f"""
<section id="sf-about" class="mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-18">
  <div class="grid grid-cols-1 gap-8 md:grid-cols-12 md:items-center">
    <div class="md:col-span-6 grid grid-cols-2 gap-3">
      <img src="{_esc(p1)}" alt="{_esc(photos[1]['alt'] if len(photos)>1 else '')}" class="h-56 sm:h-72 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
      <img src="{_esc(p2)}" alt="{_esc(photos[2]['alt'] if len(photos)>2 else '')}" class="h-56 sm:h-72 w-full rounded-[var(--radius)] object-cover border border-[var(--border)] sm:mt-8" />
    </div>
    <div class="md:col-span-6 md:pl-6 space-y-4">
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Обжарка и печь</div>
      <h2 class="font-display text-3xl sm:text-4xl font-bold leading-tight text-[var(--text)]">
        Вода проходит трёхступенчатую фильтрацию, а масло для слоек привозят с фермы под Коломной
      </h2>
      <p class="text-sm sm:text-base leading-relaxed text-[var(--muted)]">
        Мы не используем сиропы на сахаре — только собственные пюре из ягод и пряные настойки. На втором этаже оборудован тихий зал с розетками у каждого стола, куда можно зайти поработать с утра.
      </p>
      <div class="grid grid-cols-2 gap-4 border-t border-[var(--border)] pt-5 text-sm">
        <div><div class="font-display text-2xl font-bold text-[var(--primary)]">08:00</div><div class="text-xs text-[var(--muted)] mt-0.5">Первые круассаны из печи</div></div>
        <div><div class="font-display text-2xl font-bold text-[var(--primary)]">250 г</div><div class="text-xs text-[var(--muted)] mt-0.5">Пачки свежего зерна с собой</div></div>
      </div>
    </div>
  </div>
</section>""".strip()

    reviews_html = """
<section class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-16">
  <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
    <blockquote data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 sm:p-8">
      <p class="font-display text-xl sm:text-2xl leading-snug text-[var(--text)]">«Лучший утренний фильтр на Покровке: всегда попадают в дескрипторы, а на втором этаже приятно поработать два часа до созвонов.»</p>
      <footer class="mt-4 text-xs text-[var(--muted)]"><strong class="text-[var(--text)]">Мария К.</strong> · архитектор</footer>
    </blockquote>
    <blockquote data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 sm:p-8">
      <p class="font-display text-xl sm:text-2xl leading-snug text-[var(--text)]">«Миндальный круассан и пряный раф — бессменный ритуал по субботам. Видно, что не экономят ни на зерне, ни на тесте.»</p>
      <footer class="mt-4 text-xs text-[var(--muted)]"><strong class="text-[var(--text)]">Артём В.</strong> · продуктовый дизайнер</footer>
    </blockquote>
  </div>
</section>""".strip()

    return [
        _header_block(brand, [("Меню", "#sf-menu"), ("О нас", "#sf-about"), ("Адрес", "#sf-contact")], "Забронировать"),
        {"id": "b2_hero", "type": "section", "data": {"name": "Первый экран — Split с фото", "category": "hero", "html": hero_html}},
        {"id": "b3_menu", "type": "section", "data": {"name": "Интерактивное меню с табами", "category": "gallery", "html": menu_html}},
        {"id": "b4_story", "type": "section", "data": {"name": "История и пекарня", "category": "features", "html": story_html}},
        {"id": "b5_reviews", "type": "section", "data": {"name": "Отзывы гостей", "category": "testimonials", "html": reviews_html}},
        _contact_footer_block(brand, "Ждём вас на Покровке", "Бронируем столики на завтраки и вечерние встречи, также можно забрать заказ у бара.", "hi@pokrovka19.ru", "+7 (495) 621-19-08", "Москва, ул. Покровка, 19", "Забронировать стол", ["Меню", "Зерно в пачках", "Telegram"]),
    ]


def _parkour_blueprint(brand: str, photos: list[dict[str, str]], theme: dict[str, Any]) -> list[dict[str, Any]]:
    p0 = photos[0]["url"]
    p1 = photos[1]["url"] if len(photos) > 1 else p0
    p2 = photos[2]["url"] if len(photos) > 2 else p0

    hero_html = f"""
<section class="relative overflow-hidden border-b-2 border-[var(--border)]">
  <div data-sf-hero-canvas></div>
  <div class="relative z-10 mx-auto max-w-6xl px-4 pt-10 pb-14 sm:px-6 sm:pt-14 sm:pb-20">
    <div class="font-mono flex flex-wrap items-center justify-between gap-2 border-b border-[var(--border)] pb-3 text-xs uppercase tracking-widest text-[var(--muted)]">
      <span>Крытый зал 1 200 м² · м. Электрозаводская</span>
      <span class="text-[var(--primary)] font-bold">Пробная тренировка — 900 ₽</span>
    </div>
    <div class="mt-8 grid grid-cols-1 gap-8 md:grid-cols-12 md:items-end">
      <div class="md:col-span-8">
        <h1 class="font-display text-4xl sm:text-6xl lg:text-7xl font-bold uppercase leading-[0.95] tracking-tight text-[var(--text)]">
          Паркур и фриран с нуля до уверенных связок
        </h1>
      </div>
      <div class="md:col-span-4 space-y-5">
        <p class="text-sm sm:text-base leading-relaxed text-[var(--muted)]">
          Тренировки в группах до 10 человек, поролоновая яма, батуты, бетонные и деревянные блоки под контролем действующих тренеров.
        </p>
        <div class="flex flex-col sm:flex-row gap-3">
          <a href="#sf-contact" data-sf-specular class="inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-bold uppercase tracking-wide text-[var(--on-primary)]">
            Записаться на пробное
          </a>
        </div>
      </div>
    </div>
    <div class="relative mt-8 overflow-hidden border-2 border-[var(--border)]">
      <img src="{_esc(p0)}" alt="{_esc(photos[0]['alt'])}" class="h-56 sm:h-80 md:h-[420px] w-full object-cover" />
      <div class="grid grid-cols-2 sm:grid-cols-4 border-t-2 border-[var(--border)] bg-[var(--surface)] text-xs sm:text-sm divide-x divide-[var(--border)]">
        <div class="p-4"><div class="font-mono text-[var(--primary)] font-bold text-lg">1 200 м²</div><div class="text-[var(--muted)] mt-0.5">Площадь зала</div></div>
        <div class="p-4"><div class="font-mono text-[var(--primary)] font-bold text-lg">до 10 чел</div><div class="text-[var(--muted)] mt-0.5">В одной группе</div></div>
        <div class="p-4"><div class="font-mono text-[var(--primary)] font-bold text-lg">от 7 лет</div><div class="text-[var(--muted)] mt-0.5">Дети и взрослые</div></div>
        <div class="p-4"><div class="font-mono text-[var(--primary)] font-bold text-lg">09:00–22:00</div><div class="text-[var(--muted)] mt-0.5">Без выходных</div></div>
      </div>
    </div>
  </div>
</section>""".strip()

    zones_html = f"""
<section id="sf-zones" class="mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="mb-8 flex flex-col sm:flex-row sm:items-end justify-between gap-4">
    <div>
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">01 / Конструкции</div>
      <h2 class="font-display mt-1 text-3xl sm:text-5xl font-bold uppercase text-[var(--text)]">Четыре зоны для роста техники</h2>
    </div>
    <span class="text-xs text-[var(--muted)] max-w-xs">Модульные секции переставляются каждые 2 месяца, чтобы трассы не надоедали</span>
  </div>
  <div class="grid grid-cols-1 md:grid-cols-3 border-2 border-[var(--border)] divide-y-2 md:divide-y-0 md:divide-x-2 divide-[var(--border)] bg-[var(--surface)]">
    <article data-sf-shader class="flex flex-col justify-between p-5 sm:p-6">
      <div>
        <img src="{_esc(p1)}" alt="{_esc(photos[1]['alt'] if len(photos)>1 else '')}" class="h-44 w-full object-cover border border-[var(--border)] mb-4" />
        <div class="font-mono text-xs text-[var(--primary)]">ЗОНА A · 350 м²</div>
        <h3 class="font-display mt-1 text-2xl font-bold uppercase">Паркур-парк и туры</h3>
        <p class="mt-2 text-sm text-[var(--muted)]">Перила, стенки разной высоты и пролёты для точных прыжков, волт-связок и бега по стене.</p>
      </div>
    </article>
    <article data-sf-shader class="flex flex-col justify-between p-5 sm:p-6">
      <div>
        <img src="{_esc(p2)}" alt="{_esc(photos[2]['alt'] if len(photos)>2 else '')}" class="h-44 w-full object-cover border border-[var(--border)] mb-4" />
        <div class="font-mono text-xs text-[var(--primary)]">ЗОНА B · БЕЗОПАСНОСТЬ</div>
        <h3 class="font-display mt-1 text-2xl font-bold uppercase">Батуты и яма</h3>
        <p class="mt-2 text-sm text-[var(--muted)]">Спортивные сетки, акробатическая дорожка 12 м и поролоновая яма для безопасного разбора флипов.</p>
      </div>
    </article>
    <article data-sf-shader class="flex flex-col justify-between p-5 sm:p-6">
      <div class="space-y-4">
        <div class="font-mono text-xs text-[var(--primary)]">ЗОНА C · ПРОГРЕССИЯ</div>
        <h3 class="font-display text-2xl font-bold uppercase">ОФП, баланс и разбор техники</h3>
        <p class="text-sm text-[var(--muted)]">Укрепление суставов, турники, слэклайн и видеоразбор ошибок с тренером прямо после подхода.</p>
        <div class="border-t border-[var(--border)] pt-4 space-y-2 text-xs font-mono">
          <div class="flex justify-between"><span>Новички (0 уровень)</span><span class="text-[var(--primary)]">Вт Чт 19:30</span></div>
          <div class="flex justify-between"><span>Средний и связки</span><span class="text-[var(--primary)]">Пн Ср 20:00</span></div>
          <div class="flex justify-between"><span>Открытый ковёр</span><span class="text-[var(--primary)]">Сб Вс 15:00</span></div>
        </div>
      </div>
    </article>
  </div>
</section>""".strip()

    pricing_html = """
<section id="sf-pricing" class="border-t-2 border-[var(--border)] mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 mb-8">
    <div>
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">02 / Форматы</div>
      <h2 class="font-display mt-1 text-3xl sm:text-5xl font-bold uppercase">Расписание и абонементы</h2>
    </div>
    <div class="inline-flex border-2 border-[var(--border)] bg-[var(--surface)] text-xs font-mono uppercase" id="pk-cycle">
      <button type="button" data-mult="1" class="pk-btn bg-[var(--primary)] text-[var(--on-primary)] px-4 py-2 font-bold">1 месяц</button>
      <button type="button" data-mult="0.85" class="pk-btn text-[var(--muted)] px-4 py-2 font-bold">3 месяца −15%</button>
    </div>
  </div>
  <div class="grid grid-cols-1 md:grid-cols-3 gap-5">
    <div class="border-2 border-[var(--border)] bg-[var(--surface)] p-6 flex flex-col justify-between">
      <div>
        <div class="font-mono text-xs text-[var(--muted)] uppercase">Пробный визит</div>
        <div class="font-display mt-3 text-4xl font-bold">900 ₽</div>
        <p class="mt-3 text-sm text-[var(--muted)]">Полноценная тренировка в группе со страховкой, разбором техники и арендой шкафчика.</p>
      </div>
      <a href="#sf-contact" class="mt-6 block text-center border-2 border-[var(--border)] py-3 text-xs font-bold uppercase hover:bg-[var(--text)] hover:text-[var(--bg)] transition">Записаться</a>
    </div>
    <div class="border-2 border-[var(--primary)] bg-[var(--surface)] p-6 flex flex-col justify-between">
      <div>
        <div class="flex items-center justify-between font-mono text-xs uppercase">
          <span class="text-[var(--primary)] font-bold">8 тренировок</span>
          <span class="bg-[var(--primary)] text-[var(--on-primary)] px-2 py-0.5 font-bold">Основной</span>
        </div>
        <div class="font-display mt-3 text-4xl font-bold"><span class="pk-price" data-base="6400">6 400</span> ₽<span class="text-sm font-normal text-[var(--muted)]"> / мес</span></div>
        <ul class="mt-4 space-y-2 text-sm text-[var(--muted)]">
          <li>— 2 занятия в неделю по расписанию</li>
          <li>— Открытый зал в субботу включён</li>
          <li>— Заморозка 7 дней при поездке</li>
        </ul>
      </div>
      <a href="#sf-contact" data-sf-specular class="mt-6 block text-center bg-[var(--primary)] text-[var(--on-primary)] py-3 text-xs font-bold uppercase">Оформить абонемент</a>
    </div>
    <div class="border-2 border-[var(--border)] bg-[var(--surface)] p-6 flex flex-col justify-between">
      <div>
        <div class="font-mono text-xs text-[var(--muted)] uppercase">Полный безлимит</div>
        <div class="font-display mt-3 text-4xl font-bold"><span class="pk-price" data-base="9900">9 900</span> ₽<span class="text-sm font-normal text-[var(--muted)]"> / мес</span></div>
        <ul class="mt-4 space-y-2 text-sm text-[var(--muted)]">
          <li>— Любые группы + открытый зал каждый день</li>
          <li>— Батуты и акробатическая дорожка</li>
          <li>— 2 персональных разбора с тренером</li>
        </ul>
      </div>
      <a href="#sf-contact" class="mt-6 block text-center border-2 border-[var(--border)] py-3 text-xs font-bold uppercase hover:bg-[var(--text)] hover:text-[var(--bg)] transition">Выбрать тариф</a>
    </div>
  </div>
  <script>
    (function(){
      var btns = document.querySelectorAll('#pk-cycle .pk-btn');
      btns.forEach(function(b){
        b.addEventListener('click', function(){
          btns.forEach(function(x){ x.classList.remove('bg-[var(--primary)]','text-[var(--on-primary)]'); x.classList.add('text-[var(--muted)]'); });
          b.classList.add('bg-[var(--primary)]','text-[var(--on-primary)]'); b.classList.remove('text-[var(--muted)]');
          var mult = parseFloat(b.getAttribute('data-mult') || '1');
          document.querySelectorAll('.pk-price').forEach(function(el){
            var base = parseInt(el.getAttribute('data-base') || '0', 10);
            var val = Math.round((base * mult) / 10) * 10;
            el.textContent = val.toLocaleString('ru-RU');
          });
        });
      });
    })();
  </script>
</section>""".strip()

    faq_html = """
<section class="border-t-2 border-[var(--border)] mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-16">
  <div class="grid grid-cols-1 md:grid-cols-12 gap-8">
    <div class="md:col-span-4">
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">03 / Вопросы</div>
      <h2 class="font-display mt-1 text-3xl font-bold uppercase">Перед первой тренировкой</h2>
    </div>
    <div class="md:col-span-8 divide-y divide-[var(--border)] border-y border-[var(--border)]">
      <details open class="py-4"><summary class="cursor-pointer font-semibold text-base">Нужна ли физподготовка для старта?</summary><p class="mt-2 text-sm text-[var(--muted)]">Нет. Начальная группа учит правильно падать, группироваться и прыгать на невысоких конструкциях с первых занятий.</p></details>
      <details class="py-4"><summary class="cursor-pointer font-semibold text-base">Что взять с собой в зал?</summary><p class="mt-2 text-sm text-[var(--muted)]">Удобные спортивные штаны или шорты, футболку и сменные кроссовки с резиновой немаркой подошвой.</p></details>
      <details class="py-4"><summary class="cursor-pointer font-semibold text-base">Как проходят детские группы?</summary><p class="mt-2 text-sm text-[var(--muted)]">Набор от 7 лет и подростки 11–15 лет занимаются отдельно от взрослых групп под контролем двух тренеров.</p></details>
    </div>
  </div>
</section>""".strip()

    return [
        _header_block(brand, [("Зоны", "#sf-zones"), ("Абонементы", "#sf-pricing"), ("Запись", "#sf-contact")], "Пробное · 900 ₽"),
        {"id": "b2_hero", "type": "section", "data": {"name": "Главный экран — Брутализм + фото", "category": "hero", "html": hero_html}},
        {"id": "b3_zones", "type": "section", "data": {"name": "Зоны тренировок", "category": "gallery", "html": zones_html}},
        {"id": "b4_pricing", "type": "section", "data": {"name": "Абонементы с расчётом срока", "category": "pricing", "html": pricing_html}},
        {"id": "b5_faq", "type": "section", "data": {"name": "Частые вопросы", "category": "faq", "html": faq_html}},
        _contact_footer_block(brand, "Запишитесь в зал на этой неделе", "Зал в 5 минутах пешком от м. Электрозаводская, бесплатная парковка во дворе.", "jump@urban.ru", "+7 (495) 902-14-88", "Москва, ул. Большая Семёновская, 42", "Забронировать место", ["Зоны", "Тренеры", "Telegram"]),
    ]


def _architecture_blueprint(brand: str, photos: list[dict[str, str]], theme: dict[str, Any]) -> list[dict[str, Any]]:
    p0 = photos[0]["url"]
    p1 = photos[1]["url"] if len(photos) > 1 else p0
    p2 = photos[2]["url"] if len(photos) > 2 else p0
    p3 = photos[3]["url"] if len(photos) > 3 else p1

    hero_html = f"""
<section class="mx-auto max-w-6xl px-4 pt-8 pb-14 sm:px-6 sm:pt-12 sm:pb-20">
  <div class="font-mono flex items-center justify-between border-b border-[var(--border)] pb-3 text-xs uppercase tracking-widest text-[var(--muted)]">
    <span>Архитектура и интерьеры · Москва / Санкт-Петербург</span>
    <span>Основано в 2016</span>
  </div>
  <div class="mt-8 grid grid-cols-1 gap-6 md:grid-cols-12 md:items-end">
    <h1 class="font-display md:col-span-8 text-4xl sm:text-6xl font-bold leading-[1.0] tracking-tight text-[var(--text)]">
      Частные дома и общественные пространства без декоративного шума
    </h1>
    <div class="md:col-span-4 space-y-4">
      <p class="text-sm leading-relaxed text-[var(--muted)]">
        Берём на себя предпроект, архитектуру, конструктивные разделы и авторский надзор на стройплощадке до передачи ключей.
      </p>
      <a href="#sf-contact" data-sf-specular class="inline-flex items-center gap-2 bg-[var(--primary)] px-6 py-3 text-xs font-semibold uppercase tracking-wider text-[var(--on-primary)]">
        Обсудить участок <i data-lucide="arrow-up-right" class="h-4 w-4"></i>
      </a>
    </div>
  </div>
  <div class="mt-8 border border-[var(--border)] overflow-hidden">
    <img src="{_esc(p0)}" alt="{_esc(photos[0]['alt'])}" class="h-60 sm:h-80 md:h-[440px] w-full object-cover" />
  </div>
</section>""".strip()

    projects_html = f"""
<section id="sf-projects" class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="grid grid-cols-1 gap-8 md:grid-cols-12 md:items-start">
    <div class="md:col-span-7">
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)] mb-2">01 / Индекс объектов</div>
      <h2 class="font-display text-3xl sm:text-4xl font-bold text-[var(--text)] mb-6">Избранные проекты</h2>
      <div class="divide-y divide-[var(--border)] border-y border-[var(--border)]" id="arch-list">
        <button type="button" data-idx="0" data-title="Дом в Переделкино" data-meta="340 м² · Клинкер и лиственница · 2025" data-desc="Двухэтажная частная резиденция с внутренним двором и витражами в сосновый лес." data-img="{_esc(p1)}" class="arch-row w-full flex items-center justify-between py-4 px-3 text-left bg-[var(--text)] text-[var(--bg)] transition">
          <span class="font-medium"><span class="font-mono text-xs opacity-60 mr-3">01</span>Дом в Переделкино</span>
          <span class="font-mono text-xs">340 м²</span>
        </button>
        <button type="button" data-idx="1" data-title="Офис на Яузе" data-meta="620 м² · Бетон и сталь · 2026" data-desc="Реконструкция кирпичного корпуса 1928 года под инженерное бюро и библиотеку материалов." data-img="{_esc(p2)}" class="arch-row w-full flex items-center justify-between py-4 px-3 text-left hover:bg-[var(--surface)] transition">
          <span class="font-medium"><span class="font-mono text-xs opacity-60 mr-3">02</span>Офис на Яузе</span>
          <span class="font-mono text-xs">620 м²</span>
        </button>
        <button type="button" data-idx="2" data-title="Павильон у воды" data-meta="95 м² · Термоясень и стекло · 2026" data-desc="Автономный гостевой дом с консольной террасой на берегу водохранилища." data-img="{_esc(p3)}" class="arch-row w-full flex items-center justify-between py-4 px-3 text-left hover:bg-[var(--surface)] transition">
          <span class="font-medium"><span class="font-mono text-xs opacity-60 mr-3">03</span>Павильон у воды</span>
          <span class="font-mono text-xs">95 м²</span>
        </button>
      </div>
    </div>
    <div class="md:col-span-5 border border-[var(--border)] bg-[var(--surface)] p-5">
      <div class="font-mono text-[11px] uppercase tracking-wider text-[var(--primary)]" id="arch-meta">340 м² · Клинкер и лиственница · 2025</div>
      <img id="arch-img" src="{_esc(p1)}" alt="" class="mt-3 h-56 sm:h-64 w-full object-cover border border-[var(--border)]" />
      <h3 id="arch-title" class="font-display mt-4 text-2xl font-bold text-[var(--text)]">Дом в Переделкино</h3>
      <p id="arch-desc" class="mt-1.5 text-sm text-[var(--muted)]">Двухэтажная частная резиденция с внутренним двором и витражами в сосновый лес.</p>
    </div>
  </div>
  <script>
    (function(){{
      var rows = document.querySelectorAll('#arch-list .arch-row');
      rows.forEach(function(row){{
        row.addEventListener('click', function(){{
          rows.forEach(function(r){{ r.classList.remove('bg-[var(--text)]','text-[var(--bg)]'); r.classList.add('hover:bg-[var(--surface)]'); }});
          row.classList.add('bg-[var(--text)]','text-[var(--bg)]'); row.classList.remove('hover:bg-[var(--surface)]');
          document.getElementById('arch-title').textContent = row.getAttribute('data-title');
          document.getElementById('arch-meta').textContent = row.getAttribute('data-meta');
          document.getElementById('arch-desc').textContent = row.getAttribute('data-desc');
          document.getElementById('arch-img').src = row.getAttribute('data-img');
        }});
      }});
    }})();
  </script>
</section>""".strip()

    steps_html = """
<section id="sf-stages" class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="grid grid-cols-1 gap-8 md:grid-cols-12">
    <div class="md:col-span-5 md:sticky md:top-24 self-start">
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)] mb-2">02 / Как работаем</div>
      <h2 class="font-display text-3xl sm:text-4xl font-bold text-[var(--text)]">Фиксируем этапы, смету и авторский надзор в договоре</h2>
      <p class="mt-3 text-sm leading-relaxed text-[var(--muted)]">Редкие материалы, точные узлы примыкания и понятный график платежей без сюрпризов в смете строительства.</p>
    </div>
    <div class="md:col-span-7 divide-y divide-[var(--border)] border-t md:border-t-0 border-[var(--border)]">
      <div class="py-5 first:pt-0"><div class="font-mono text-xs text-[var(--primary)]">01 · АНАЛИЗ УЧАСТКА</div><h3 class="mt-1 text-lg font-bold">Геология, рельеф и концепция</h3><p class="mt-1.5 text-sm text-[var(--muted)]">Ориентируем дом по сторонам света, прорабатываем планировки и макет объёмов за 3 недели.</p></div>
      <div class="py-5"><div class="font-mono text-xs text-[var(--primary)]">02 · ЧЕРТЕЖИ</div><h3 class="mt-1 text-lg font-bold">Архитектурный и конструктивный разделы</h3><p class="mt-1.5 text-sm text-[var(--muted)]">Полный альбом РД, ведомость материалов и увязка инженерных систем для строительной бригады.</p></div>
      <div class="py-5"><div class="font-mono text-xs text-[var(--primary)]">03 · РЕАЛИЗАЦИЯ</div><h3 class="mt-1 text-lg font-bold">Авторский надзор</h3><p class="mt-1.5 text-sm text-[var(--muted)]">Регулярные выезды на объект, контроль узлов и приёмка фасадов вплоть до расстановки мебели.</p></div>
    </div>
  </div>
</section>""".strip()

    return [
        _header_block(brand, [("Проекты", "#sf-projects"), ("Этапы", "#sf-stages"), ("Контакты", "#sf-contact")], "Обсудить объект"),
        {"id": "b2_hero", "type": "section", "data": {"name": "Первый экран — Эдиториал и фото", "category": "hero", "html": hero_html}},
        {"id": "b3_projects", "type": "section", "data": {"name": "Интерактивный индекс объектов", "category": "gallery", "html": projects_html}},
        {"id": "b4_stages", "type": "section", "data": {"name": "Этапы проектирования", "category": "features", "html": steps_html}},
        _contact_footer_block(brand, "Обсудим ваш объект", "Пришлите площадь, город или ссылку на участок — подготовим расчёт стоимости и сроков.", "arch@forma.ru", "+7 (495) 810-24-11", "Москва, Хлебозавод, 9", "Отправить бриф", ["Проекты", "Instagram", "Контакты"]),
    ]


def _saas_blueprint(brand: str, photos: list[dict[str, str]], theme: dict[str, Any]) -> list[dict[str, Any]]:
    hero_html = f"""
<section class="relative overflow-hidden">
  <div data-sf-hero-canvas></div>
  <div class="relative z-10 mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-20 grid grid-cols-1 gap-10 md:grid-cols-12 md:items-center">
    <div class="md:col-span-6 space-y-5">
      <div class="font-mono inline-flex items-center gap-2 rounded-full border border-[var(--border)] bg-[var(--surface)] px-3.5 py-1 text-xs text-[var(--primary)]">
        <i data-lucide="sparkles" class="h-3.5 w-3.5"></i> Интеграция с WB, Ozon и CRM за 5 минут
      </div>
      <h1 class="font-display text-3xl sm:text-5xl font-bold leading-[1.06] tracking-tight text-[var(--text)]">
        Управляйте остатками и выручкой в одном окне
      </h1>
      <p class="text-base leading-relaxed text-[var(--muted)]">
        {_esc(brand)} сверяет данные по всем складам каждые 5 минут, сам рассчитывает закупку у поставщиков и предупреждает о кассовых разрывах заранее.
      </p>
      <div class="flex flex-col sm:flex-row gap-3 pt-1">
        <a href="#sf-contact" data-sf-specular class="inline-flex items-center justify-center gap-2 rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]">
          Начать 14 дней бесплатно <i data-lucide="arrow-right" class="h-4 w-4"></i>
        </a>
        <a href="#sf-pricing" class="inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-6 py-3.5 text-sm font-semibold text-[var(--text)]">
          Смотреть тарифы
        </a>
      </div>
    </div>
    <div class="md:col-span-6">
      <div data-sf-shader class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5 sm:p-6 shadow-2xl">
        <div class="flex items-center justify-between border-b border-[var(--border)] pb-3 text-xs">
          <span class="font-medium text-[var(--text)]">Чистая маржа по каналам</span>
          <span class="font-mono text-emerald-400">+28.4% за месяц</span>
        </div>
        <div class="mt-5 grid grid-cols-6 items-end gap-2.5 h-32 pb-2 border-b border-[var(--border)]">
          <div class="rounded-t" style="height:38%;background:var(--border);"></div>
          <div class="rounded-t" style="height:54%;background:var(--border);"></div>
          <div class="rounded-t" style="height:48%;background:var(--primary);opacity:0.4;"></div>
          <div class="rounded-t" style="height:72%;background:var(--primary);opacity:0.65;"></div>
          <div class="rounded-t" style="height:86%;background:var(--primary);opacity:0.85;"></div>
          <div class="rounded-t" style="height:100%;background:var(--primary);"></div>
        </div>
        <div class="mt-4 grid grid-cols-3 gap-3 text-xs">
          <div class="rounded-[calc(var(--radius)*0.7)] border border-[var(--border)] bg-[var(--bg)] p-3"><div class="text-[var(--muted)]">SKU</div><div class="font-mono mt-1 text-base font-bold">14 280</div></div>
          <div class="rounded-[calc(var(--radius)*0.7)] border border-[var(--border)] bg-[var(--bg)] p-3"><div class="text-[var(--muted)]">Заказов/д</div><div class="font-mono mt-1 text-base font-bold">840</div></div>
          <div class="rounded-[calc(var(--radius)*0.7)] border border-[var(--border)] bg-[var(--bg)] p-3"><div class="text-[var(--muted)]">Аптайм</div><div class="font-mono mt-1 text-base font-bold text-[var(--primary)]">99.98%</div></div>
        </div>
      </div>
    </div>
  </div>
</section>""".strip()

    bento_html = """
<section id="sf-features" class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="max-w-2xl mb-10">
    <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Возможности платформы</div>
    <h2 class="font-display mt-2 text-3xl sm:text-4xl font-bold">Никаких сводных таблиц вручную</h2>
  </div>
  <div class="grid grid-cols-1 md:grid-cols-12 gap-5">
    <div data-sf-spotlight class="md:col-span-7 rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 sm:p-8 flex flex-col justify-between">
      <div>
        <div class="font-mono text-xs text-[var(--primary)] mb-2">01 · АВТО-ЗАКУПКИ</div>
        <h3 class="font-display text-2xl font-bold">Прогноз спроса на 30 дней вперёд</h3>
        <p class="mt-2.5 text-sm leading-relaxed text-[var(--muted)]">Система учитывает сезонность, скорость отгрузок на склады маркетплейсов и заранее формирует готовый заказ поставщику в XLS и 1С.</p>
      </div>
      <div class="mt-6 grid grid-cols-2 gap-3 text-xs">
        <div class="rounded-[calc(var(--radius)*0.7)] border border-[var(--border)] bg-[var(--bg)] p-3"><span class="text-[var(--muted)]">Замороженный остаток</span><div class="font-mono font-bold text-sm mt-1">−34% на складе</div></div>
        <div class="rounded-[calc(var(--radius)*0.7)] border border-[var(--border)] bg-[var(--bg)] p-3"><span class="text-[var(--muted)]">Скорость сверки</span><div class="font-mono font-bold text-sm mt-1">каждые 5 мин</div></div>
      </div>
    </div>
    <div data-sf-spotlight class="md:col-span-5 rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 sm:p-8 space-y-6">
      <div>
        <div class="font-mono text-xs text-[var(--primary)] mb-2">02 · КОМАНДА</div>
        <h3 class="font-display text-xl font-bold">Уведомления в Telegram</h3>
        <p class="mt-1.5 text-sm text-[var(--muted)]">Моментальные отчёты по выручке за смену и предупреждения, если заканчивается ходовой размер.</p>
      </div>
      <div class="border-t border-[var(--border)] pt-5">
        <div class="font-mono text-xs text-[var(--primary)] mb-2">03 · 152-ФЗ</div>
        <h3 class="font-display text-xl font-bold">Серверы в РФ и бэкапы</h3>
        <p class="mt-1.5 text-sm text-[var(--muted)]">Шифрование токенов API, разделение прав менеджеров и журнал изменений каждой операции.</p>
      </div>
    </div>
  </div>
</section>""".strip()

    pricing_html = """
<section id="sf-pricing" class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="text-center max-w-xl mx-auto mb-10">
    <h2 class="font-display text-3xl sm:text-4xl font-bold">Тарифы с оплатой по СБП и безналу</h2>
    <div class="mt-5 inline-flex rounded-full border border-[var(--border)] bg-[var(--surface)] p-1 text-xs font-semibold" id="saas-bill">
      <button type="button" data-m="1" class="sb-btn rounded-full bg-[var(--primary)] text-[var(--on-primary)] px-4 py-2 transition">Помесячно</button>
      <button type="button" data-m="0.8" class="sb-btn rounded-full text-[var(--muted)] px-4 py-2 transition">На год (−20%)</button>
    </div>
  </div>
  <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
    <div class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 flex flex-col justify-between">
      <div><h3 class="text-lg font-bold">Старт</h3><div class="font-display mt-3 text-3xl font-bold"><span class="sb-p" data-b="1900">1 900</span> ₽<span class="text-sm font-normal text-[var(--muted)]"> / мес</span></div><ul class="mt-5 space-y-2.5 text-sm text-[var(--muted)]"><li>✓ 1 магазин до 500 SKU</li><li>✓ Сверка каждые 30 минут</li><li>✓ Отчёты в Telegram</li></ul></div>
      <a href="#sf-contact" class="mt-6 block text-center rounded-[var(--radius)] border border-[var(--border)] py-3 text-sm font-semibold">Выбрать</a>
    </div>
    <div data-sf-shader class="rounded-[var(--radius)] border-2 border-[var(--primary)] bg-[var(--surface)] p-6 flex flex-col justify-between">
      <div><div class="flex items-center justify-between"><h3 class="text-lg font-bold">Команда</h3><span class="rounded-full bg-[var(--primary)] text-[var(--on-primary)] px-2.5 py-0.5 text-[11px] font-bold">Хит</span></div><div class="font-display mt-3 text-3xl font-bold"><span class="sb-p" data-b="4900">4 900</span> ₽<span class="text-sm font-normal text-[var(--muted)]"> / мес</span></div><ul class="mt-5 space-y-2.5 text-sm"><li>✓ До 10 000 SKU и 5 кабинетов</li><li>✓ Автозаказ в 1С и МойСклад</li><li>✓ Прогноз остатков на 30 дней</li></ul></div>
      <a href="#sf-contact" data-sf-specular class="mt-6 block text-center rounded-[var(--radius)] bg-[var(--primary)] text-[var(--on-primary)] py-3 text-sm font-semibold">Подключить 14 дней</a>
    </div>
    <div class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 flex flex-col justify-between">
      <div><h3 class="text-lg font-bold">Сеть</h3><div class="font-display mt-3 text-3xl font-bold"><span class="sb-p" data-b="12900">12 900</span> ₽<span class="text-sm font-normal text-[var(--muted)]"> / мес</span></div><ul class="mt-5 space-y-2.5 text-sm text-[var(--muted)]"><li>✓ Безлимит SKU и пользователей</li><li>✓ Выделенный SLA 99.98%</li><li>✓ Оплата по счёту с закрывающими</li></ul></div>
      <a href="#sf-contact" class="mt-6 block text-center rounded-[var(--radius)] border border-[var(--border)] py-3 text-sm font-semibold">Запросить пилот</a>
    </div>
  </div>
  <script>
    (function(){
      var btns=document.querySelectorAll('#saas-bill .sb-btn');
      btns.forEach(function(b){
        b.addEventListener('click',function(){
          btns.forEach(function(x){ x.classList.remove('bg-[var(--primary)]','text-[var(--on-primary)]'); x.classList.add('text-[var(--muted)]'); });
          b.classList.add('bg-[var(--primary)]','text-[var(--on-primary)]'); b.classList.remove('text-[var(--muted)]');
          var m=parseFloat(b.getAttribute('data-m')||'1');
          document.querySelectorAll('.sb-p').forEach(function(p){
            var base=parseInt(p.getAttribute('data-b')||'0',10);
            p.textContent=(Math.round((base*m)/10)*10).toLocaleString('ru-RU');
          });
        });
      });
    })();
  </script>
</section>""".strip()

    faq_html = """
<section class="border-t border-[var(--border)] mx-auto max-w-3xl px-4 py-12 sm:px-6 sm:py-16">
  <h2 class="font-display text-center text-3xl font-bold mb-8">Частые вопросы</h2>
  <div class="space-y-3">
    <details open class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5"><summary class="cursor-pointer font-semibold">Сколько времени занимает подключение?</summary><p class="mt-2 text-sm text-[var(--muted)]">Достаточно вставить API-токен маркетплейса — первые остатки и продажи загрузятся за 3 минуты.</p></details>
    <details class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5"><summary class="cursor-pointer font-semibold">Можно ли оплатить от юридического лица?</summary><p class="mt-2 text-sm text-[var(--muted)]">Да, выставляем счёт с ЭДО или мгновенную оплату через СБП без комиссии.</p></details>
  </div>
</section>""".strip()

    return [
        _header_block(brand, [("Возможности", "#sf-features"), ("Тарифы", "#sf-pricing"), ("Контакты", "#sf-contact")], "Попробовать"),
        {"id": "b2_hero", "type": "section", "data": {"name": "Hero + живой дашборд", "category": "hero", "html": hero_html}},
        {"id": "b3_bento", "type": "section", "data": {"name": "Bento-функции платформы", "category": "features", "html": bento_html}},
        {"id": "b4_pricing", "type": "section", "data": {"name": "Тарифы с переключателем", "category": "pricing", "html": pricing_html}},
        {"id": "b5_faq", "type": "section", "data": {"name": "Вопросы и ответы", "category": "faq", "html": faq_html}},
        _contact_footer_block(brand, "Запросите демонстрацию на ваших данных", "Инженер покажет расчёт остатков за 20 минут и поможет с переносом таблиц.", "team@cloudpulse.ru", "+7 (495) 600-88-12", "Москва, Пресненская наб., 8", "Заказать демо", ["Документация", "Тарифы", "Telegram"]),
    ]


def _clinic_or_beauty_blueprint(brand: str, photos: list[dict[str, str]], theme: dict[str, Any], is_beauty: bool) -> list[dict[str, Any]]:
    p0 = photos[0]["url"]
    p1 = photos[1]["url"] if len(photos) > 1 else p0
    p2 = photos[2]["url"] if len(photos) > 2 else p0

    badge = "Эстетика и заботливый сервис · Запись онлайн" if is_beauty else "Бережная стоматология без боли"
    h1 = "Уход, после которого не хочется прятаться за фильтрами" if is_beauty else "Точная диагностика и лечение без боли с первого визита"
    sub = "Авторские уходы, окрашивания и эстетика кожи на проверенных составах." if is_beauty else "3D-снимок, фиксированная смета до начала лечения и врачи со стажем от 10 лет."
    services = (
        [("Уход за кожей лица", "4 800 ₽", "Атравматичная чистка, энзимный пилинг и подбор домашнего ухода."),
         ("Сложное окрашивание", "9 500 ₽", "Бережный выход в естественный блонд или глубокий оттенок с защитой волос."),
         ("Маникюр и восстановление", "2 900 ₽", "Стерилизация инструментов по СанПиН, японское укрепление пластины.")]
        if is_beauty else
        [("Гигиена полости рта AirFlow", "5 500 ₽", "Бережное удаление налёта и укрепление эмали фторлаком за 45 минут."),
         ("Лечение под микроскопом", "от 6 900 ₽", "Сохраняем здоровые ткани зуба с 20-кратным увеличением."),
         ("3D-диагностика и план лечения", "0 ₽", "Понятный план и точная стоимость на бумаге до начала процедур.")]
    )

    hero_html = f"""
<section class="mx-auto max-w-6xl px-4 py-10 sm:px-6 sm:py-16">
  <div class="grid grid-cols-1 gap-8 md:grid-cols-12 md:items-center">
    <div class="md:col-span-6 space-y-5">
      <div class="inline-flex items-center gap-2 rounded-full border border-[var(--border)] bg-[var(--surface)] px-3.5 py-1 text-xs font-semibold text-[var(--primary)]">{_esc(badge)}</div>
      <h1 class="font-display text-3xl sm:text-5xl font-bold leading-[1.06] text-[var(--text)]">{_esc(h1)}</h1>
      <p class="text-base leading-relaxed text-[var(--muted)]">{_esc(sub)}</p>
      <div class="flex flex-col sm:flex-row gap-3 pt-1">
        <a href="#sf-contact" data-sf-specular class="inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]">Выбрать время приёма</a>
        <a href="#sf-services" class="inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-6 py-3.5 text-sm font-semibold">Прайс-лист</a>
      </div>
    </div>
    <div class="md:col-span-6 grid grid-cols-12 gap-3">
      <img src="{_esc(p0)}" alt="{_esc(photos[0]['alt'])}" class="col-span-8 h-64 sm:h-80 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
      <img src="{_esc(p1)}" alt="{_esc(photos[1]['alt'] if len(photos)>1 else '')}" class="col-span-4 h-64 sm:h-80 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
    </div>
  </div>
</section>""".strip()

    services_html = f"""
<section id="sf-services" class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 mb-10">
    <div>
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Услуги и стоимость</div>
      <h2 class="font-display mt-1 text-3xl sm:text-4xl font-bold">Прозрачный прайс до начала визита</h2>
    </div>
  </div>
  <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
    {''.join(f"<article data-sf-spotlight class='rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 flex flex-col justify-between'><div><div class='font-mono text-sm font-bold text-[var(--primary)]'>{_esc(price)}</div><h3 class='font-display mt-2 text-xl font-bold'>{_esc(title)}</h3><p class='mt-2 text-sm text-[var(--muted)]'>{_esc(desc)}</p></div><a href='#sf-contact' class='mt-6 inline-flex items-center gap-1 text-xs font-semibold text-[var(--primary)]'>Записаться <i data-lucide='arrow-right' class='h-3.5 w-3.5'></i></a></article>" for title, price, desc in services)}
  </div>
</section>""".strip()

    approach_html = f"""
<section id="sf-about" class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-16">
  <div class="grid grid-cols-1 gap-8 md:grid-cols-12 md:items-center">
    <img src="{_esc(p2)}" alt="" class="md:col-span-5 h-64 sm:h-72 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
    <div class="md:col-span-7 md:pl-6 space-y-4">
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Подход</div>
      <h2 class="font-display text-3xl font-bold">Никакой спешки в расписании и навязанных доплат</h2>
      <p class="text-sm sm:text-base text-[var(--muted)] leading-relaxed">На каждого гостя закладываем от 60 минут, чтобы спокойно обсудить ожидания и состояние до процедуры. Все инструменты проходят полный цикл автоклавирования.</p>
    </div>
  </div>
</section>""".strip()

    faq_html = """
<section class="border-t border-[var(--border)] mx-auto max-w-3xl px-4 py-12 sm:px-6 sm:py-16">
  <h2 class="font-display text-center text-3xl font-bold mb-6">Вопросы гостей</h2>
  <div class="space-y-3">
    <details open class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5"><summary class="cursor-pointer font-semibold">Как можно перенести запись?</summary><p class="mt-2 text-sm text-[var(--muted)]">Достаточно написать в Telegram или позвонить минимум за 4 часа до визита.</p></details>
    <details class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5"><summary class="cursor-pointer font-semibold">Меняется ли названная в смете цена?</summary><p class="mt-2 text-sm text-[var(--muted)]">Нет, итоговая стоимость фиксируется перед началом и не растёт в процессе.</p></details>
  </div>
</section>""".strip()

    return [
        _header_block(brand, [("Услуги", "#sf-services"), ("Подход", "#sf-about"), ("Контакты", "#sf-contact")], "Записаться"),
        {"id": "b2_hero", "type": "section", "data": {"name": "Главный экран", "category": "hero", "html": hero_html}},
        {"id": "b3_services", "type": "section", "data": {"name": "Услуги и прайс", "category": "features", "html": services_html}},
        {"id": "b4_approach", "type": "section", "data": {"name": "О пространстве и заботе", "category": "gallery", "html": approach_html}},
        {"id": "b5_faq", "type": "section", "data": {"name": "Вопросы", "category": "faq", "html": faq_html}},
        _contact_footer_block(brand, "Запишитесь на удобный день", "Администратор подберёт окно на сегодня или завтра и напомнит перед визитом.", "care@clinic.ru", "+7 (495) 540-22-10", "Москва, ул. Малая Бронная, 15", "Записаться", ["Услуги", "Отзывы", "Контакты"]),
    ]


def _generic_brand_blueprint(
    prompt: str,
    brand: str,
    photos: list[dict[str, str]],
) -> list[dict[str, Any]]:
    p0 = photos[0]["url"]
    p1 = photos[1]["url"] if len(photos) > 1 else p0
    p2 = photos[2]["url"] if len(photos) > 2 else p0
    short_desc = prompt.strip()[:160]

    hero_html = f"""
<section class="relative overflow-hidden">
  <div data-sf-hero-canvas></div>
  <div class="relative z-10 mx-auto max-w-6xl px-4 py-10 sm:px-6 sm:py-16 grid grid-cols-1 gap-8 md:grid-cols-12 md:items-center">
    <div class="md:col-span-6 space-y-5">
      <div class="font-mono inline-flex items-center gap-2 rounded-full border border-[var(--border)] bg-[var(--surface)] px-3.5 py-1 text-xs text-[var(--primary)]">
        {_esc(brand)} · Направление под ключ
      </div>
      <h1 class="font-display text-3xl sm:text-5xl font-bold leading-[1.06] text-[var(--text)]">
        {_esc(brand)}: продуманное решение без лишних задержек
      </h1>
      <p class="text-base leading-relaxed text-[var(--muted)]">
        {_esc(short_desc)}. Фиксируем этапы работы, держим прямую связь с командой и доводим каждый запуск до измеримого результата.
      </p>
      <div class="flex flex-col sm:flex-row gap-3 pt-1">
        <a href="#sf-contact" data-sf-specular class="inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]">
          Обсудить задачу
        </a>
        <a href="#sf-work" class="inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-6 py-3.5 text-sm font-semibold">
          Как работаем
        </a>
      </div>
    </div>
    <div class="md:col-span-6">
      <div class="overflow-hidden rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-2.5">
        <img src="{_esc(p0)}" alt="{_esc(photos[0]['alt'])}" class="h-64 sm:h-80 md:h-[400px] w-full rounded-[calc(var(--radius)*0.7)] object-cover" />
      </div>
    </div>
  </div>
</section>""".strip()

    work_html = f"""
<section id="sf-work" class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="max-w-2xl mb-10">
    <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Примеры и подход</div>
    <h2 class="font-display mt-2 text-3xl sm:text-4xl font-bold">Собранные проекты</h2>
  </div>
  <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
    <article data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] overflow-hidden">
      <img src="{_esc(p1)}" alt="" class="h-56 w-full object-cover" />
      <div class="p-6">
        <div class="font-mono text-xs text-[var(--primary)]">01 · ОСНОВНОЙ ЗАПУСК</div>
        <h3 class="font-display mt-1 text-xl font-bold">Проработка задачи и прототип</h3>
        <p class="mt-2 text-sm text-[var(--muted)]">Снимаем ключевые требования за один звонок и показываем рабочий результат в первую неделю.</p>
      </div>
    </article>
    <article data-sf-spotlight class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] overflow-hidden">
      <img src="{_esc(p2)}" alt="" class="h-56 w-full object-cover" />
      <div class="p-6">
        <div class="font-mono text-xs text-[var(--primary)]">02 · СОПРОВОЖДЕНИЕ</div>
        <h3 class="font-display mt-1 text-xl font-bold">Передача и дальнейшая поддержка</h3>
        <p class="mt-2 text-sm text-[var(--muted)]">Понятные отчёты, документация для вашей команды и гибкие условия развития.</p>
      </div>
    </article>
  </div>
</section>""".strip()

    steps_html = """
<section class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-16">
  <div class="divide-y divide-[var(--border)] border-y border-[var(--border)] max-w-4xl">
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 py-5"><div class="flex items-center gap-3"><span class="font-mono text-xs text-[var(--primary)] font-bold">01</span><span class="font-semibold">Смета и сроки до старта</span></div><span class="text-sm text-[var(--muted)]">Не меняются без нового ТЗ</span></div>
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 py-5"><div class="flex items-center gap-3"><span class="font-mono text-xs text-[var(--primary)] font-bold">02</span><span class="font-semibold">Прямой чат со специалистами</span></div><span class="text-sm text-[var(--muted)]">Без цепочек менеджеров</span></div>
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 py-5"><div class="flex items-center gap-3"><span class="font-mono text-xs text-[var(--primary)] font-bold">03</span><span class="font-semibold">Оплата по этапам или СБП</span></div><span class="text-sm text-[var(--muted)]">Полный пакет документов</span></div>
  </div>
</section>""".strip()

    faq_html = """
<section class="mx-auto max-w-3xl px-4 py-10 sm:px-6">
  <details open class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5 mb-3"><summary class="cursor-pointer font-semibold">Как быстро стартуем?</summary><p class="mt-2 text-sm text-[var(--muted)]">Первая встреча и оценка задачи — в течение 24 часов после заявки.</p></details>
  <details class="rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5"><summary class="cursor-pointer font-semibold">Можно ли скорректировать наполнение позже?</summary><p class="mt-2 text-sm text-[var(--muted)]">Да, все разделы гибко настраиваются и обновляются по ходу проекта.</p></details>
</section>""".strip()

    return [
        _header_block(brand, [("Проекты", "#sf-work"), ("Контакты", "#sf-contact")], "Обсудить"),
        {"id": "b2_hero", "type": "section", "data": {"name": "Первый экран", "category": "hero", "html": hero_html}},
        {"id": "b3_work", "type": "section", "data": {"name": "Проекты и формат", "category": "gallery", "html": work_html}},
        {"id": "b4_steps", "type": "section", "data": {"name": "Условия работы", "category": "features", "html": steps_html}},
        {"id": "b5_faq", "type": "section", "data": {"name": "Частые вопросы", "category": "faq", "html": faq_html}},
        _contact_footer_block(brand, "Оставьте контакты для консультации", "Напишите коротко о задаче — вернёмся с предложением в тот же день.", "hello@project.ru", "+7 (999) 240-18-90", "Москва, центр", "Отправить заявку", ["Проекты", "Оферта", "Telegram"]),
    ]


def _barbershop_blueprint(brand: str, city: str, photos: list[dict[str, str]]) -> list[dict[str, Any]]:
    p0 = photos[0]["url"]
    p1 = photos[1]["url"] if len(photos) > 1 else p0
    p2 = photos[2]["url"] if len(photos) > 2 else p0

    hero_html = f"""
<section class="mx-auto max-w-6xl px-4 pt-10 pb-14 sm:px-6 sm:pt-14 sm:pb-20">
  <div class="grid grid-cols-1 gap-8 md:grid-cols-12 md:items-center">
    <div class="md:col-span-6 space-y-5">
      <div class="font-mono inline-flex items-center gap-2 border-b border-[var(--primary)] pb-1 text-xs uppercase tracking-widest text-[var(--primary)]">
        {_esc(city)} · Мужская парикмахерская · 10:00–22:00
      </div>
      <h1 class="font-display text-4xl sm:text-6xl font-bold leading-[1.03] text-[var(--text)]">
        Точная мужская стрижка и бритьё без суеты
      </h1>
      <p class="text-base leading-relaxed text-[var(--muted)]">
        {_esc(brand)} — спокойный мужской клуб в центре: работаем с геометрией головы, подбираем форму под рост волос и бреем опасным лезвием с горячим компрессом.
      </p>
      <div class="flex flex-col sm:flex-row gap-3 pt-2">
        <a href="#sf-contact" data-sf-specular class="inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-bold text-[var(--on-primary)]">
          Записаться к мастеру
        </a>
        <a href="#sf-prices" class="inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-6 py-3.5 text-sm font-semibold">
          Прайс на услуги
        </a>
      </div>
    </div>
    <div class="md:col-span-6">
      <div class="overflow-hidden rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-2">
        <img src="{_esc(p0)}" alt="{_esc(photos[0]['alt'])}" class="h-72 sm:h-96 w-full rounded-[calc(var(--radius)*0.7)] object-cover" />
      </div>
    </div>
  </div>
</section>""".strip()

    menu_html = """
<section id="sf-prices" class="border-t border-[var(--border)] mx-auto max-w-6xl px-4 py-14 sm:px-6 sm:py-20">
  <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 pb-8 border-b border-[var(--border)]">
    <div>
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Услуги и мастера</div>
      <h2 class="font-display mt-2 text-3xl sm:text-4xl font-bold">Фиксированный прайс</h2>
    </div>
    <div class="inline-flex rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-1 text-xs font-semibold" id="barber-tabs">
      <button type="button" data-tier="master" class="br-tab rounded-[calc(var(--radius)*0.7)] bg-[var(--primary)] text-[var(--on-primary)] px-4 py-2 transition">Мастер</button>
      <button type="button" data-tier="senior" class="br-tab rounded-[calc(var(--radius)*0.7)] text-[var(--muted)] px-4 py-2 transition">Топ-барбер</button>
    </div>
  </div>
  <div class="grid grid-cols-1 md:grid-cols-2 gap-x-12 divide-y md:divide-y-0 border-b border-[var(--border)]">
    <div class="divide-y divide-[var(--border)]">
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Мужская стрижка</div><div class="text-xs text-[var(--muted)] mt-0.5">Консультация, мытьё головы, укладка · 60 мин</div></div><span class="font-mono text-base font-bold text-[var(--primary)] br-price" data-m="1800" data-s="2400">1 800 ₽</span></div>
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Стрижка бороды и усов</div><div class="text-xs text-[var(--muted)] mt-0.5">Оформление ножницами, шейвер, масло · 40 мин</div></div><span class="font-mono text-base font-bold text-[var(--primary)] br-price" data-m="1200" data-s="1600">1 200 ₽</span></div>
    </div>
    <div class="divide-y divide-[var(--border)] border-t md:border-t-0 border-[var(--border)]">
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Комбо: стрижка + борода</div><div class="text-xs text-[var(--muted)] mt-0.5">Полный уход и распаривание полотенцем · 90 мин</div></div><span class="font-mono text-base font-bold text-[var(--primary)] br-price" data-m="2600" data-s="3400">2 600 ₽</span></div>
      <div class="flex items-baseline justify-between py-5 gap-4"><div><div class="font-semibold text-base">Королевское бритьё</div><div class="text-xs text-[var(--muted)] mt-0.5">Опасная бритва, эфирные масла, уход · 45 мин</div></div><span class="font-mono text-base font-bold text-[var(--primary)] br-price" data-m="1700" data-s="2200">1 700 ₽</span></div>
    </div>
  </div>
  <script>
    (function(){
      var btns = document.querySelectorAll('#barber-tabs .br-tab');
      btns.forEach(function(b){
        b.addEventListener('click', function(){
          btns.forEach(function(x){ x.classList.remove('bg-[var(--primary)]','text-[var(--on-primary)]'); x.classList.add('text-[var(--muted)]'); });
          b.classList.add('bg-[var(--primary)]','text-[var(--on-primary)]'); b.classList.remove('text-[var(--muted)]');
          var tier = b.getAttribute('data-tier');
          document.querySelectorAll('.br-price').forEach(function(el){
            var v = parseInt(el.getAttribute(tier === 'senior' ? 'data-s' : 'data-m') || '0', 10);
            el.textContent = v.toLocaleString('ru-RU') + ' ₽';
          });
        });
      });
    })();
  </script>
</section>""".strip()

    gallery_html = f"""
<section class="mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-16">
  <div class="grid grid-cols-1 gap-6 md:grid-cols-12 md:items-center">
    <div class="md:col-span-6 grid grid-cols-2 gap-3">
      <img src="{_esc(p1)}" alt="" class="h-60 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
      <img src="{_esc(p2)}" alt="" class="h-60 w-full rounded-[var(--radius)] object-cover border border-[var(--border)]" />
    </div>
    <div class="md:col-span-6 md:pl-6 space-y-4">
      <div class="font-mono text-xs uppercase tracking-widest text-[var(--primary)]">Атмосфера клуба</div>
      <h2 class="font-display text-3xl font-bold">Кресла Takara Belmont, односолодовый кофе и никаких очередей</h2>
      <p class="text-sm sm:text-base text-[var(--muted)] leading-relaxed">Перед началом работы барбер уточняет привычный пробор и сколько времени вы готовы тратить на укладку утром. Инструменты дезинфицируются в УЗ-ванне при вас.</p>
    </div>
  </div>
</section>""".strip()

    return [
        _header_block(brand, [("Услуги", "#sf-prices"), ("Контакты", "#sf-contact")], "Записаться"),
        {"id": "b2_hero", "type": "section", "data": {"name": "Первый экран барбершопа", "category": "hero", "html": hero_html}},
        {"id": "b3_menu", "type": "section", "data": {"name": "Прайс Мастер / Топ-барбер", "category": "pricing", "html": menu_html}},
        {"id": "b4_interior", "type": "section", "data": {"name": "Атмосфера и мастера", "category": "gallery", "html": gallery_html}},
        _contact_footer_block(brand, f"Запись в барбершоп ({city})", "Удобные окна на сегодня и выходные — выберите услугу в комментарии.", "barber@steelblade.ru", "+7 (843) 210-44-18", f"{city}, ул. Баумана, 24", "Забронировать кресло", ["Услуги", "Мастера", "Telegram"]),
    ]


def _extract_city(prompt: str) -> str:
    p = prompt.lower()
    cities = [
        ("казан", "Казань"), ("петербург", "Санкт-Петербург"), ("питер", "Санкт-Петербург"),
        ("спб", "Санкт-Петербург"), ("москв", "Москва"), ("сочи", "Сочи"),
        ("новосибир", "Новосибирск"), ("екатеринбург", "Екатеринбург"), ("краснодар", "Краснодар"),
    ]
    for stem, label in cities:
        if stem in p:
            return label
    return "Москва"


def _extract_brand(prompt: str, fallback: str) -> str:
    quoted = re.search(r"[«\"']([^«\"']{2,32})[»\"']", prompt)
    if quoted:
        return quoted.group(1).strip()
    caps = re.search(r"\b([A-ZА-ЯЁ]{3,}(?:\s+[A-ZА-ЯЁ]{2,})?)\b", prompt)
    if caps and caps.group(1).strip().upper() not in ("B2B", "WB", "OZON", "SAAS", "UI", "UX", "AI"):
        return caps.group(1).strip()
    return fallback


def build_demo_studio_site(
    prompt: str,
    niche: str | None = None,
    style: str | None = None,
    brand_name: str | None = None,
    colors: dict[str, str] | None = None,
) -> dict[str, Any]:
    direction = draw_design_direction(prompt, niche=niche, style=style, colors=colors)
    pal = direction["palette"]
    fonts = direction["fonts"]
    photos = get_fallback_photos(prompt, niche=niche, limit=4)

    text = f"{prompt} {niche or ''}".lower()
    city = _extract_city(prompt)

    if brand_name and brand_name.strip():
        brand = brand_name.strip()
    elif any(k in text for k in ("барбер", "бритв", "barber")):
        brand = _extract_brand(prompt, "Сталь и Бритва")
    elif any(k in text for k in ("авто", "детейлинг", "полиров", "плёнк")):
        brand = _extract_brand(prompt, "APEX DETAILING")
    elif any(k in text for k in ("йога", "пилатес", "стретчинг")):
        brand = _extract_brand(prompt, "ПРАНА СТУДИЯ")
    elif any(k in text for k in ("ресторан", "бистро", "паст", "пицц", "суши", "кухн")):
        brand = _extract_brand(prompt, "Osteria Solyanka")
    elif any(k in text for k in ("кофе", "пекар", "кафе", "круассан")):
        brand = _extract_brand(prompt, "Покровка 19")
    elif any(k in text for k in ("паркур", "фриран", "фитнес", "бокс", "кроссфит")):
        brand = _extract_brand(prompt, "URBAN JUMP")
    elif any(k in text for k in ("курс", "школ", "обучен", "ментор", "интенсив")):
        brand = _extract_brand(prompt, "SkillPulse")
    elif any(k in text for k in ("одежд", "шоурум", "гардероб", "худи", "тренч")):
        brand = _extract_brand(prompt, "MONO")
    elif any(k in text for k in ("архитектур", "бюро", "интерьер")):
        brand = _extract_brand(prompt, "ФОРМА БЮРО")
    elif any(k in text for k in ("стоматолог", "клиник", "медиц")):
        brand = _extract_brand(prompt, "Estetica Clinic")
    elif any(k in text for k in ("красот", "салон", "спа", "маникюр")):
        brand = _extract_brand(prompt, "LUMIÉRE")
    elif any(k in text for k in ("saas", "crm", "маркетплейс", "остатк", "аналитик", "склад", "облак", "b2b")):
        brand = _extract_brand(prompt, "СкладПро")
    else:
        words = [w for w in re.findall(r"[А-Яа-яA-Za-z0-9]+", prompt) if len(w) > 3]
        brand = words[0].capitalize() if words else "NovaLab"

    theme: dict[str, Any] = {
        "primaryColor": pal["primaryColor"],
        "bgColor": pal["bgColor"],
        "surfaceColor": pal["surfaceColor"],
        "textColor": pal["textColor"],
        "mutedColor": pal["mutedColor"],
        "borderColor": pal["borderColor"],
        "fontFamily": f"'{fonts['body']}', Inter, system-ui, sans-serif",
        "fontDisplay": fonts["display"],
        "fontMono": fonts["mono"],
        "borderRadius": pal["borderRadius"],
        "heroEffect": "aurora" if pal["style"] == "dark" else "none",
        "textEffect": "none",
        "cardEffect": "spotlight",
        "microControls": "rubber",
        "buttonEffect": "specular",
        "designStyle": "brutalist-grid" if pal["borderRadius"] in ("0px", "2px") else ("editorial-light" if pal["style"] == "light" else "glass-dark"),
    }

    if any(k in text for k in ("барбер", "бритв", "barber")):
        blocks = _barbershop_blueprint(brand, city, photos)
    elif any(k in text for k in ("авто", "детейлинг", "полиров", "плёнк")):
        blocks = build_auto_blocks(brand, city, photos, _header_block, _contact_footer_block)
    elif any(k in text for k in ("йога", "пилатес", "стретчинг")):
        blocks = build_yoga_blocks(brand, city, photos, _header_block, _contact_footer_block)
    elif any(k in text for k in ("ресторан", "бистро", "паст", "пицц", "суши", "кухн")):
        blocks = build_restaurant_blocks(brand, city, photos, _header_block, _contact_footer_block)
    elif any(k in text for k in ("кофе", "пекар", "кафе", "круассан")):
        blocks = _coffee_blueprint(brand, photos, theme)
    elif any(k in text for k in ("паркур", "фриран", "фитнес", "бокс", "кроссфит", "трениров", "зал")):
        blocks = _parkour_blueprint(brand, photos, theme)
    elif any(k in text for k in ("курс", "школ", "обучен", "ментор", "интенсив")):
        blocks = build_education_blocks(brand, prompt, photos, _header_block, _contact_footer_block)
    elif any(k in text for k in ("одежд", "шоурум", "гардероб", "худи", "тренч")):
        blocks = build_fashion_blocks(brand, photos, _header_block, _contact_footer_block)
    elif any(k in text for k in ("архитектур", "интерьер", "бюро", "недвижимост")):
        blocks = _architecture_blueprint(brand, photos, theme)
    elif any(k in text for k in ("стоматолог", "клиник", "врач", "медиц", "красот", "салон", "спа", "маникюр")):
        is_beauty = any(k in text for k in ("красот", "салон", "спа", "маникюр"))
        blocks = _clinic_or_beauty_blueprint(brand, photos, theme, is_beauty=is_beauty)
    elif any(k in text for k in ("saas", "crm", "сервис", "аналитик", "склад", "маркетплейс", "остатк", "облак", "приложен", "бот", "ai", "ии")):
        blocks = _saas_blueprint(brand, photos, theme)
    else:
        blocks = _generic_brand_blueprint(prompt, brand, photos)

    return {"title": f"{brand} — официальный сайт", "theme": theme, "blocks": blocks}
