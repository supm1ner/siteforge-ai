import html
from typing import Any


def _e(val: Any) -> str:
    return html.escape(str(val or ""))


def _contrast_on_hex(hex_color: str) -> str:
    h = str(hex_color or "#6366f1").strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        return "#ffffff"
    try:
        r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    except ValueError:
        return "#ffffff"
    luma = 0.299 * r + 0.587 * g + 0.114 * b
    return "#0a0a0c" if luma > 162 else "#ffffff"


def _default_border(bg_hex: str) -> str:
    h = str(bg_hex or "#090d16").strip().lstrip("#")
    if len(h) == 6:
        try:
            r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
            luma = 0.299 * r + 0.587 * g + 0.114 * b
            return "rgba(255,255,255,0.14)" if luma < 140 else "rgba(15,23,42,0.13)"
        except ValueError:
            pass
    return "rgba(255,255,255,0.14)"


def _render_legacy_block(blk: dict[str, Any], theme: dict[str, Any]) -> str:
    btype = blk.get("type", "")
    d = blk.get("data", {})
    hero_layout = theme.get("heroLayout", "centered")
    feat_layout = theme.get("featuresLayout", "cards")

    if btype == "header":
        links = "".join(
            f"<a href='#sf-contact' class='text-sm text-[var(--muted)] hover:text-[var(--text)] transition'>{_e(l)}</a>"
            for l in (d.get("links") or [])
        )
        mob_links = "".join(
            f"<a href='#sf-contact' class='block py-2 text-sm border-b border-[var(--border)]'>{_e(l)}</a>"
            for l in (d.get("links") or [])
        )
        uid = f"leg_nav_{_e(blk.get('id', 'hdr'))}"
        return (
            f"<header class='sticky top-0 z-40 border-b border-[var(--border)] bg-[var(--bg)]/90 backdrop-blur-md'>"
            f"<div class='mx-auto flex max-w-6xl items-center justify-between gap-4 px-4 py-3.5 sm:px-6'>"
            f"<div class='font-display truncate text-lg sm:text-xl font-bold tracking-tight'>{_e(d.get('brand'))}</div>"
            f"<nav class='hidden md:flex items-center gap-6'>{links}</nav>"
            f"<div class='flex items-center gap-2'>"
            f"<a href='#sf-contact' data-sf-specular class='inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-4 py-2 text-xs sm:text-sm font-semibold text-[var(--on-primary)]'>{_e(d.get('ctaText') or 'Связаться')}</a>"
            f"<button type='button' data-sf-menu-btn='{uid}' aria-label='Меню' class='md:hidden h-9 w-9 inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)]'><i data-lucide='menu' class='h-4 w-4'></i></button>"
            f"</div></div><div id='{uid}' class='hidden md:hidden border-t border-[var(--border)] px-4 py-2'>{mob_links}</div></header>"
        )

    if btype == "hero":
        badge = f"<div class='mb-4 inline-flex items-center rounded-full border border-[var(--border)] bg-[var(--surface)] px-3.5 py-1 font-mono text-xs uppercase tracking-wider text-[var(--primary)]'>{_e(d.get('badge'))}</div>" if d.get("badge") else ""
        sec_cta = (
            f"<a href='#sf-features' class='inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-6 py-3.5 text-sm font-semibold'>{_e(d.get('secondaryCta'))}</a>"
            if d.get("secondaryCta")
            else ""
        )
        hl = f"<div class='mt-5 text-xs sm:text-sm text-[var(--muted)]'>{_e(d.get('highlight'))}</div>" if d.get("highlight") else ""
        if hero_layout == "split":
            hero_img = f"<img src='{_e(d.get('image'))}' alt='' class='mb-4 h-52 w-full rounded-[calc(var(--radius)*0.7)] object-cover'>" if d.get("image") else ""
            rows = "".join(
                f"<div class='flex items-center justify-between rounded-[calc(var(--radius)*0.7)] border border-[var(--border)] bg-[var(--bg)] px-4 py-3 text-xs sm:text-sm'><span class='text-[var(--muted)]'>{_e(it.get('label'))}</span><b class='text-[var(--primary)]'>{_e(it.get('value'))}</b></div>"
                for it in (d.get("items") or [])
            )
            return (
                f"<section class='relative overflow-hidden'><div data-sf-hero-canvas></div>"
                f"<div class='relative z-10 mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-20 grid grid-cols-1 gap-8 md:grid-cols-12 md:items-center'>"
                f"<div class='md:col-span-7 space-y-5'>{badge}<h1 class='font-display text-3xl sm:text-5xl font-extrabold leading-[1.06]'>{_e(d.get('title'))}</h1><p class='text-base sm:text-lg text-[var(--muted)] max-w-xl'>{_e(d.get('subtitle'))}</p><div class='flex flex-col sm:flex-row gap-3 pt-1'><a href='#sf-contact' data-sf-specular class='inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]'>{_e(d.get('primaryCta'))}</a>{sec_cta}</div></div>"
                f"<div class='md:col-span-5 rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5'>{hero_img}<div class='font-mono text-xs uppercase tracking-wider text-[var(--primary)] mb-3'>{_e(d.get('highlight') or 'Актуально')}</div><div class='space-y-2.5'>{rows}</div></div>"
                f"</div></section>"
            )
        if hero_layout == "editorial":
            hero_banner = f"<div class='mt-8 overflow-hidden rounded-[var(--radius)] border border-[var(--border)]'><img src='{_e(d.get('image'))}' alt='' class='h-60 sm:h-80 md:h-96 w-full object-cover'></div>" if d.get("image") else ""
            return (
                f"<section class='relative overflow-hidden'><div data-sf-hero-canvas></div>"
                f"<div class='relative z-10 mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-16'><div class='border-b border-[var(--border)] pb-3 font-mono text-xs uppercase tracking-widest text-[var(--muted)]'>{_e(d.get('badge') or 'Проект')}</div>"
                f"<h1 class='font-display mt-6 max-w-4xl text-3xl sm:text-5xl md:text-6xl font-extrabold leading-[1.04]'>{_e(d.get('title'))}</h1>"
                f"<div class='mt-6 grid grid-cols-1 md:grid-cols-12 gap-6 items-end'><p class='md:col-span-8 text-base sm:text-lg text-[var(--muted)]'>{_e(d.get('subtitle'))}</p><div class='md:col-span-4 md:text-right'><a href='#sf-contact' data-sf-specular class='inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]'>{_e(d.get('primaryCta'))}</a></div></div>"
                f"{hero_banner}</div></section>"
            )
        return (
            f"<section class='relative overflow-hidden px-4 py-14 sm:px-6 sm:py-24 text-center'><div data-sf-hero-canvas></div>"
            f"<div class='relative z-10 mx-auto max-w-3xl'>{badge}<h1 class='font-display text-3xl sm:text-5xl md:text-6xl font-extrabold leading-[1.06]'>{_e(d.get('title'))}</h1>"
            f"<p class='mx-auto mt-5 max-w-2xl text-base sm:text-lg text-[var(--muted)]'>{_e(d.get('subtitle'))}</p>"
            f"<div class='mt-8 flex flex-col sm:flex-row justify-center gap-3'><a href='#sf-contact' data-sf-specular class='inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-7 py-3.5 text-sm font-semibold text-[var(--on-primary)]'>{_e(d.get('primaryCta'))}</a>{sec_cta}</div>{hl}</div></section>"
        )

    if btype == "stats":
        items = "".join(
            f"<div data-sf-spotlight class='rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5 text-center'><div class='font-display text-2xl sm:text-3xl font-extrabold text-[var(--primary)]'>{_e(it.get('value'))}</div><div class='mt-1 text-xs sm:text-sm text-[var(--muted)]'>{_e(it.get('label'))}</div></div>"
            for it in (d.get("items") or [])
        )
        title = f"<h2 class='font-display mb-8 text-center text-2xl sm:text-3xl font-bold'>{_e(d.get('title'))}</h2>" if d.get("title") else ""
        return f"<section class='mx-auto max-w-6xl px-4 py-12 sm:px-6'>{title}<div class='grid grid-cols-2 md:grid-cols-4 gap-4'>{items}</div></section>"

    if btype == "features":
        head = f"<div class='mb-10 text-center max-w-2xl mx-auto'><h2 class='font-display text-2xl sm:text-4xl font-bold'>{_e(d.get('title'))}</h2><p class='mt-2 text-sm sm:text-base text-[var(--muted)]'>{_e(d.get('subtitle'))}</p></div>"
        items_list = d.get("items") or []
        if feat_layout == "list":
            rows = "".join(
                f"<div class='flex flex-col sm:flex-row sm:items-center justify-between gap-2 py-5 border-b border-[var(--border)]'><div><span class='font-mono text-xs text-[var(--primary)] font-bold mr-2'>0{i+1}</span><b class='text-base'>{_e(it.get('title'))}</b></div><div class='text-sm text-[var(--muted)] sm:max-w-md sm:text-right'>{_e(it.get('description'))}</div></div>"
                for i, it in enumerate(items_list)
            )
            return f"<section id='sf-features' class='mx-auto max-w-5xl px-4 py-12 sm:px-6'>{head}<div class='border-t border-[var(--border)]'>{rows}</div></section>"
        cards = "".join(
            f"<div data-sf-spotlight class='rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 {'md:col-span-2' if feat_layout == 'bento' and i == 0 else ''}'><div class='mb-4 inline-flex h-9 w-9 items-center justify-center rounded-[calc(var(--radius)*0.6)] bg-[var(--primary)] text-[var(--on-primary)] font-mono text-xs font-bold'>0{i+1}</div><h3 class='font-display text-lg font-bold'>{_e(it.get('title'))}</h3><p class='mt-2 text-sm text-[var(--muted)]'>{_e(it.get('description'))}</p></div>"
            for i, it in enumerate(items_list)
        )
        return f"<section id='sf-features' class='mx-auto max-w-6xl px-4 py-12 sm:px-6'>{head}<div class='grid grid-cols-1 md:grid-cols-3 gap-5'>{cards}</div></section>"

    if btype == "gallery":
        head = f"<div class='mb-10 text-center max-w-2xl mx-auto'><h2 class='font-display text-2xl sm:text-4xl font-bold'>{_e(d.get('title'))}</h2><p class='mt-2 text-sm sm:text-base text-[var(--muted)]'>{_e(d.get('subtitle'))}</p></div>"
        cards = []
        for it in d.get("items") or []:
            img_tag = f"<img src='{_e(it.get('image'))}' alt='' class='h-48 w-full object-cover'>" if it.get("image") else ""
            cards.append(
                f"<div data-sf-spotlight class='overflow-hidden rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)]'><div class='relative h-48 bg-[var(--bg)] flex items-end p-3'>{img_tag}<span class='relative z-10 rounded-full bg-black/70 px-3 py-1 text-xs font-semibold text-white'>{_e(it.get('tag'))}</span></div><div class='p-5'><h3 class='font-display text-lg font-bold'>{_e(it.get('title'))}</h3><p class='mt-1.5 text-sm text-[var(--muted)]'>{_e(it.get('description'))}</p></div></div>"
            )
        return f"<section class='mx-auto max-w-6xl px-4 py-12 sm:px-6'>{head}<div class='grid grid-cols-1 md:grid-cols-3 gap-6'>{''.join(cards)}</div></section>"

    if btype == "pricing":
        head = f"<div class='mb-10 text-center max-w-2xl mx-auto'><h2 class='font-display text-2xl sm:text-4xl font-bold'>{_e(d.get('title'))}</h2><p class='mt-2 text-sm sm:text-base text-[var(--muted)]'>{_e(d.get('subtitle'))}</p></div>"
        cards = []
        for p in d.get("items") or []:
            bdr = "border-2 border-[var(--primary)]" if p.get("popular") else "border border-[var(--border)]"
            badge = "<span class='rounded-full bg-[var(--primary)] px-2.5 py-0.5 text-[11px] font-bold text-[var(--on-primary)]'>Хит</span>" if p.get("popular") else ""
            feats = "".join(f"<li>✓ {_e(f)}</li>" for f in (p.get("features") or []))
            cards.append(
                f"<div class='rounded-[var(--radius)] {bdr} bg-[var(--surface)] p-6 flex flex-col justify-between'><div><div class='flex items-center justify-between'><h3 class='text-lg font-bold'>{_e(p.get('name'))}</h3>{badge}</div><div class='font-display mt-3 text-3xl font-bold'>{_e(p.get('price'))} <span class='text-sm font-normal text-[var(--muted)]'>{_e(p.get('period'))}</span></div><ul class='mt-5 space-y-2 text-sm text-[var(--muted)]'>{feats}</ul></div><a href='#sf-contact' class='mt-6 block text-center rounded-[var(--radius)] bg-[var(--primary)] py-3 text-sm font-semibold text-[var(--on-primary)]'>{_e(p.get('cta') or 'Выбрать')}</a></div>"
            )
        return f"<section id='sf-pricing' class='mx-auto max-w-6xl px-4 py-12 sm:px-6'>{head}<div class='grid grid-cols-1 md:grid-cols-3 gap-6'>{''.join(cards)}</div></section>"

    if btype == "testimonials":
        items = "".join(
            f"<div class='rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6'><p class='text-base italic leading-relaxed'>«{_e(it.get('text'))}»</p><div class='mt-4 text-xs'><b class='text-sm'>{_e(it.get('author'))}</b><div class='text-[var(--muted)]'>{_e(it.get('role'))}</div></div></div>"
            for it in (d.get("items") or [])
        )
        return f"<section class='mx-auto max-w-5xl px-4 py-12 sm:px-6'><h2 class='font-display mb-8 text-center text-2xl sm:text-3xl font-bold'>{_e(d.get('title'))}</h2><div class='grid grid-cols-1 md:grid-cols-2 gap-6'>{items}</div></section>"

    if btype == "faq":
        items = "".join(
            f"<details class='rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5'><summary class='cursor-pointer font-semibold'>{_e(it.get('q'))}</summary><p class='mt-2 text-sm text-[var(--muted)]'>{_e(it.get('a'))}</p></details>"
            for it in (d.get("items") or [])
        )
        return f"<section class='mx-auto max-w-3xl px-4 py-12 sm:px-6'><h2 class='font-display mb-8 text-center text-2xl sm:text-3xl font-bold'>{_e(d.get('title'))}</h2><div class='space-y-3'>{items}</div></section>"

    if btype == "cta":
        return (
            f"<section class='mx-auto max-w-5xl px-4 py-12 sm:px-6'><div class='rounded-[var(--radius)] bg-[var(--primary)] p-8 sm:p-12 text-center text-[var(--on-primary)]'>"
            f"<h2 class='font-display text-2xl sm:text-4xl font-extrabold'>{_e(d.get('title'))}</h2><p class='mt-2 text-sm sm:text-base opacity-90'>{_e(d.get('subtitle'))}</p>"
            f"<div class='mt-6'><a href='#sf-contact' class='inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--bg)] px-7 py-3 text-sm font-bold text-[var(--text)]'>{_e(d.get('ctaText') or 'Оставить заявку')}</a></div></div></section>"
        )

    if btype == "liquid_showcase":
        items_json = html.escape(json_dumps_safe(d.get("items") or []))
        return (
            f"<section class='mx-auto max-w-6xl px-4 py-12 sm:px-6'><div class='grid grid-cols-1 md:grid-cols-12 gap-8 items-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 sm:p-10'>"
            f"<div class='md:col-span-5'><div class='font-mono text-xs uppercase tracking-widest text-[var(--primary)]'>{_e(d.get('badge'))}</div><h2 class='font-display mt-2 text-2xl sm:text-3xl font-bold'>{_e(d.get('title'))}</h2><p class='mt-3 text-sm text-[var(--muted)]'>{_e(d.get('subtitle'))}</p></div>"
            f"<div class='md:col-span-7 relative h-72 overflow-hidden rounded-[var(--radius)] border border-[var(--border)] bg-[var(--bg)]' data-sf-liquid-orbits='{items_json}'></div>"
            f"</div></section>"
        )

    if btype == "contact":
        return (
            f"<section id='sf-contact' class='mx-auto max-w-5xl px-4 py-12 sm:px-6'><div class='grid grid-cols-1 md:grid-cols-2 gap-8'>"
            f"<div><h2 class='font-display text-2xl sm:text-3xl font-bold'>{_e(d.get('title'))}</h2><p class='mt-2 text-sm text-[var(--muted)]'>{_e(d.get('subtitle'))}</p>"
            f"<div class='mt-6 space-y-2 text-sm'><div>{_e(d.get('phone'))}</div><div>{_e(d.get('email'))}</div><div>{_e(d.get('address'))}</div></div></div>"
            f"<form class='rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 space-y-3' onsubmit=\"event.preventDefault();this.querySelector('button').innerText='Заявка отправлена!'\">"
            f"<input type='text' placeholder='Ваше имя' required class='w-full rounded-[var(--radius)] border border-[var(--border)] bg-[var(--bg)] px-3.5 py-2.5 text-sm outline-none'>"
            f"<input type='text' placeholder='Телефон или Telegram' required class='w-full rounded-[var(--radius)] border border-[var(--border)] bg-[var(--bg)] px-3.5 py-2.5 text-sm outline-none'>"
            f"<button type='submit' class='w-full rounded-[var(--radius)] bg-[var(--primary)] py-3 text-sm font-semibold text-[var(--on-primary)]'>{_e(d.get('buttonText') or 'Отправить')}</button></form>"
            f"</div></section>"
        )

    if btype == "footer":
        links = "".join(f"<span>{_e(l)}</span>" for l in (d.get("links") or []))
        return (
            f"<footer class='border-t border-[var(--border)] px-4 py-8 sm:px-6 text-sm'><div class='mx-auto flex max-w-6xl flex-col sm:flex-row justify-between items-center gap-4'>"
            f"<b>{_e(d.get('brand'))}</b><span class='text-[var(--muted)]'>{_e(d.get('copyright'))}</span><div class='flex gap-4 text-[var(--muted)]'>{links}</div>"
            f"</div></footer>"
        )

    return ""


def json_dumps_safe(val: Any) -> str:
    import json

    return json.dumps(val, ensure_ascii=False)


def _render_block_wrapper(blk: dict[str, Any], theme: dict[str, Any], editor_mode: bool) -> str:
    b_id = _e(blk.get("id", "blk"))
    b_type = blk.get("type", "")
    d = blk.get("data", {})
    if b_type == "section" and isinstance(d.get("html"), str):
        inner = d["html"]
    else:
        inner = _render_legacy_block(blk, theme)

    if not inner:
        return ""

    if editor_mode:
        label = _e(d.get("name") or d.get("category") or b_type)
        return f"<div data-block-id='{b_id}' data-block-label='{label}' class='sf-edit-wrap'>{inner}</div>"
    return f"<div data-block-id='{b_id}'>{inner}</div>"


def _vue_bits_runtime_js(hero_effect: str, card_effect: str, primary: str) -> str:
    return f"""
(function(){{
  if (window.lucide && window.lucide.createIcons) {{ window.lucide.createIcons(); }}
  document.querySelectorAll('[data-sf-menu-btn]').forEach(function(btn){{
    btn.addEventListener('click', function(e){{
      e.preventDefault();
      var target = document.getElementById(btn.getAttribute('data-sf-menu-btn'));
      if (target) target.classList.toggle('hidden');
    }});
  }});

  // Hero effect canvas (Aurora / Particles / Liquid Circles)
  var heroFx = {json_dumps_safe(hero_effect or 'none')};
  var primary = {json_dumps_safe(primary or '#6366f1')};
  if (heroFx && heroFx !== 'none') {{
    document.querySelectorAll('[data-sf-hero-canvas]').forEach(function(host){{
      var fxLayer = host;
      if (host.tagName !== 'DIV' || host.children.length > 0) {{
        if (window.getComputedStyle(host).position === 'static') host.style.position = 'relative';
        host.style.overflow = 'hidden';
        fxLayer = document.createElement('div');
        fxLayer.style.cssText = 'position:absolute;inset:0;pointer-events:none;overflow:hidden;z-index:0;';
        host.insertBefore(fxLayer, host.firstChild);
        Array.from(host.children).forEach(function(ch){{
          if (ch !== fxLayer && ch.tagName !== 'SCRIPT') {{
            if (window.getComputedStyle(ch).position === 'static') ch.style.position = 'relative';
            ch.style.zIndex = ch.style.zIndex || '1';
          }}
        }});
      }} else {{
        fxLayer.style.position = 'absolute';
        fxLayer.style.inset = '0';
        fxLayer.style.pointerEvents = 'none';
        fxLayer.style.overflow = 'hidden';
        fxLayer.style.zIndex = '0';
      }}
      if (heroFx === 'aurora' || heroFx === 'aurora-particles') {{
        var glow = document.createElement('div');
        glow.style.cssText = 'position:absolute;inset:-25%;background:radial-gradient(circle at 25% 20%, ' + primary + '33, transparent 50%), radial-gradient(circle at 80% 45%, #06b6d428, transparent 50%);filter:blur(40px);pointer-events:none;';
        fxLayer.appendChild(glow);
      }}
      if (heroFx === 'particles' || heroFx === 'aurora-particles') {{
        var cvs = document.createElement('canvas');
        cvs.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;opacity:0.6;';
        fxLayer.appendChild(cvs);
        var ctx = cvs.getContext('2d');
        var pts = Array.from({{length: 28}}, function(){{ return {{x: Math.random(), y: Math.random(), vx: (Math.random()-0.5)*0.0008, vy: (Math.random()-0.5)*0.0008, r: 1 + Math.random()*1.8}}; }});
        function drawP(){{
          if (!cvs.parentNode) return;
          var w = cvs.width = cvs.offsetWidth || 800, h = cvs.height = cvs.offsetHeight || 400;
          ctx.clearRect(0,0,w,h);
          ctx.fillStyle = primary;
          pts.forEach(function(p){{
            p.x = (p.x + p.vx + 1) % 1; p.y = (p.y + p.vy + 1) % 1;
            ctx.beginPath(); ctx.arc(p.x*w, p.y*h, p.r, 0, Math.PI*2); ctx.fill();
          }});
          requestAnimationFrame(drawP);
        }}
        requestAnimationFrame(drawP);
      }}
      if (heroFx === 'liquid-circles') {{
        var lc = document.createElement('canvas');
        lc.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;opacity:0.45;';
        fxLayer.appendChild(lc);
        var lctx = lc.getContext('2d'), t = 0;
        function drawL(){{
          if (!lc.parentNode) return;
          var w = lc.width = lc.offsetWidth || 800, h = lc.height = lc.offsetHeight || 400;
          t += 0.015; lctx.clearRect(0,0,w,h);
          for (var i=0; i<5; i++) {{
            var cx = w*(0.2+i*0.16) + Math.sin(t+i)*35, cy = h*0.5 + Math.cos(t*0.8+i)*35;
            lctx.beginPath(); lctx.arc(cx, cy, 42 + (i%2)*18, 0, Math.PI*2);
            lctx.strokeStyle = primary + '88'; lctx.lineWidth = 2; lctx.stroke();
          }}
          requestAnimationFrame(drawL);
        }}
        requestAnimationFrame(drawL);
      }}
    }});
  }}

  // Interactive Liquid Orbits block
  document.querySelectorAll('[data-sf-liquid-orbits]').forEach(function(box){{
    var items = [];
    try {{ items = JSON.parse(box.getAttribute('data-sf-liquid-orbits') || '[]'); }} catch(e){{}}
    box.style.display = 'flex'; box.style.flexWrap = 'wrap'; box.style.alignItems = 'center'; box.style.justifyContent = 'center'; box.style.gap = '14px'; box.style.padding = '20px';
    items.forEach(function(it){{
      var el = document.createElement('div');
      el.style.cssText = 'width:88px;height:88px;border-radius:999px;border:2px solid ' + (it.color || primary) + ';display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:700;font-size:12px;transition:transform .25s ease;';
      el.innerHTML = '<span>' + (it.label||'') + '</span><span style="font-size:10px;opacity:.65;">' + (it.sub||'') + '</span>';
      el.addEventListener('mouseenter', function(){{ el.style.transform='scale(1.08)'; }});
      el.addEventListener('mouseleave', function(){{ el.style.transform='scale(1)'; }});
      box.appendChild(el);
    }});
  }});

  // Spotlight & Specular micro-feedback
  var cardFx = {json_dumps_safe(card_effect or 'spotlight')};
  if (cardFx !== 'none') {{
    document.querySelectorAll('[data-sf-spotlight], [data-sf-shader]').forEach(function(card){{
      card.style.position = card.style.position || 'relative';
      card.addEventListener('mousemove', function(ev){{
        var r = card.getBoundingClientRect();
        var x = ev.clientX - r.left, y = ev.clientY - r.top;
        card.style.backgroundImage = 'radial-gradient(280px circle at ' + x + 'px ' + y + 'px, ' + primary + '18, transparent 70%)';
      }});
      card.addEventListener('mouseleave', function(){{ card.style.backgroundImage = ''; }});
    }});
  }}
}})();
"""


def _extract_meta_description(site: dict[str, Any]) -> str:
    import re

    explicit = str(site.get("description") or "").strip()
    if explicit:
        return explicit[:160]
    for blk in site.get("blocks") or []:
        btype = blk.get("type", "")
        d = blk.get("data") or {}
        if btype == "hero" and d.get("subtitle"):
            return str(d["subtitle"]).strip()[:160]
        if btype == "section" and isinstance(d.get("html"), str):
            m = re.search(r"<p[^>]*>(.*?)</p>", d["html"], re.S | re.I)
            if m:
                txt = re.sub(r"<[^>]+>", " ", m.group(1))
                txt = re.sub(r"\s+", " ", txt).strip()
                if len(txt) > 15:
                    return txt[:160]
    return str(site.get("title") or "Сайт на SiteForge AI")[:160]


def render_site_html(
    site: dict[str, Any],
    editor_mode: bool = False,
    selected_block_id: str | None = None,
) -> str:
    t = site.get("theme") or {}
    primary = str(t.get("primaryColor") or "#6366f1")
    bg = str(t.get("bgColor") or "#090d16")
    surface = str(t.get("surfaceColor") or "#111827")
    text = str(t.get("textColor") or "#f8fafc")
    muted = str(t.get("mutedColor") or "#94a3b8")
    border = str(t.get("borderColor") or _default_border(bg))
    radius = str(t.get("borderRadius") or "12px")
    font_display = str(t.get("fontDisplay") or "Inter").strip("'\"")
    font_body_raw = str(t.get("fontFamily") or "Inter, system-ui, sans-serif")
    font_body = font_body_raw.split(",")[0].strip().strip("'\"") or "Inter"
    font_mono = str(t.get("fontMono") or "JetBrains Mono").strip("'\"")
    on_primary = _contrast_on_hex(primary)
    meta_desc = _extract_meta_description(site)
    body_fx_classes = []
    if str(t.get("buttonEffect") or "specular") != "classic":
        body_fx_classes.append("sf-specular-on")
    if str(t.get("cardEffect") or "spotlight") == "shader":
        body_fx_classes.append("sf-shader-on")
    body_fx_str = " ".join(body_fx_classes)

    sections = "\n".join(_render_block_wrapper(b, t, editor_mode) for b in (site.get("blocks") or []))
    runtime_js = _vue_bits_runtime_js(t.get("heroEffect", "none"), t.get("cardEffect", "spotlight"), primary)

    editor_css = """
    .sf-edit-wrap { position: relative; cursor: pointer; transition: outline .15s ease; }
    .sf-edit-wrap:hover { outline: 2px dashed rgba(99,102,241,0.65); outline-offset: -2px; }
    .sf-edit-wrap.is-selected { outline: 2px solid #6366f1; outline-offset: -2px; box-shadow: inset 0 0 0 3px rgba(99,102,241,0.18); }
    .sf-edit-wrap:hover::after, .sf-edit-wrap.is-selected::after {
      content: attr(data-block-label);
      position: absolute;
      top: 10px;
      left: 12px;
      z-index: 60;
      padding: 4px 10px;
      border-radius: 999px;
      background: rgba(15, 23, 42, 0.88);
      color: #f8fafc;
      border: 1px solid rgba(99, 102, 241, 0.55);
      font: 600 11px/1.2 Inter, system-ui, sans-serif;
      letter-spacing: 0.02em;
      pointer-events: none;
      backdrop-filter: blur(6px);
    }
    .sf-edit-wrap.is-selected::after {
      background: #6366f1;
      border-color: #a5b4fc;
      color: #ffffff;
    }
    """ if editor_mode else ""

    editor_js = f"""
    (function(){{
      var sel = {json_dumps_safe(selected_block_id)};
      if (sel) {{
        var cur = document.querySelector('[data-block-id="' + sel + '"]');
        if (cur) cur.classList.add('is-selected');
      }}
      document.addEventListener('click', function(e){{
        var link = e.target.closest('a[href]');
        if (link && (link.getAttribute('href') || '').startsWith('#')) return;
        var wrap = e.target.closest('[data-block-id]');
        if (wrap) {{
          if (link) e.preventDefault();
          document.querySelectorAll('.sf-edit-wrap').forEach(function(el){{ el.classList.remove('is-selected'); }});
          wrap.classList.add('is-selected');
          window.parent.postMessage({{ type: 'siteforge:select', blockId: wrap.getAttribute('data-block-id') }}, '*');
        }}
      }}, true);
    }})();
    """ if editor_mode else ""

    fonts_url = (
        "https://fonts.googleapis.com/css2?"
        "family=Cormorant+Garamond:wght@600;700&"
        "family=Golos+Text:wght@400;500;600;700&"
        "family=Inter:wght@400;500;600;700;800&"
        "family=JetBrains+Mono:wght@400;600;700&"
        "family=Manrope:wght@400;600;700&"
        "family=Onest:wght@400;600;700&"
        "family=Oswald:wght@500;700&"
        "family=Playfair+Display:wght@600;700&"
        "family=Unbounded:wght@500;700;800&display=swap"
    )

    return f"""<!doctype html>
<html lang="ru" class="scroll-smooth">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{_e(site.get('title', 'SiteForge Site'))}</title>
  <meta name="description" content="{_e(meta_desc)}">
  <meta property="og:title" content="{_e(site.get('title', 'SiteForge Site'))}">
  <meta property="og:description" content="{_e(meta_desc)}">
  <meta property="og:type" content="website">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{fonts_url}" rel="stylesheet">
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{
      theme: {{
        extend: {{
          colors: {{
            primary: 'var(--primary)',
            secondary: 'var(--surface)',
            surface: 'var(--surface)',
            bg: 'var(--bg)',
            ink: 'var(--text)',
            muted: 'var(--muted)'
          }},
          fontFamily: {{
            display: ['var(--font-display)', 'Inter', 'sans-serif'],
            sans: ['var(--font-body)', 'Inter', 'system-ui', 'sans-serif'],
            mono: ['var(--font-mono)', 'JetBrains Mono', 'monospace']
          }}
        }}
      }}
    }};
  </script>
  <style>
    :root {{
      --primary: {_e(primary)};
      --on-primary: {_e(on_primary)};
      --bg: {_e(bg)};
      --surface: {_e(surface)};
      --text: {_e(text)};
      --muted: {_e(muted)};
      --border: {_e(border)};
      --radius: {_e(radius)};
      --font-display: '{_e(font_display)}', Georgia, sans-serif;
      --font-body: '{_e(font_body)}', Inter, system-ui, sans-serif;
      --font-mono: '{_e(font_mono)}', ui-monospace, monospace;
    }}
    *, *::before, *::after {{ box-sizing: border-box; }}
    html, body {{
      margin: 0;
      padding: 0;
      background-color: var(--bg);
      color: var(--text);
      font-family: var(--font-body);
      overflow-x: hidden;
      -webkit-font-smoothing: antialiased;
    }}
    img {{ max-width: 100%; }}
    .font-display {{ font-family: var(--font-display); }}
    .font-mono {{ font-family: var(--font-mono); }}
    @keyframes sf-marquee {{ 0% {{ transform: translateX(0); }} 100% {{ transform: translateX(-50%); }} }}
    @keyframes sf-shader-glow {{
      0%, 100% {{ box-shadow: 0 0 0 1px color-mix(in srgb, var(--primary) 30%, transparent), 0 10px 28px -12px color-mix(in srgb, var(--primary) 22%, transparent); }}
      50% {{ box-shadow: 0 0 0 1px color-mix(in srgb, var(--primary) 68%, #06b6d4), 0 14px 36px -10px color-mix(in srgb, var(--primary) 36%, transparent); }}
    }}
    .sf-marquee-track {{ display: flex; width: max-content; animation: sf-marquee 26s linear infinite; }}
    .sf-marquee-track:hover {{ animation-play-state: paused; }}
    .sf-specular-on [data-sf-specular] {{ position: relative; overflow: hidden; transition: transform .2s ease, filter .2s ease; }}
    .sf-specular-on [data-sf-specular]::after {{
      content: ""; position: absolute; top: -40%; bottom: -40%; left: -120%; width: 55%;
      background: linear-gradient(110deg, transparent 20%, rgba(255,255,255,0.34) 50%, transparent 80%);
      transform: skewX(-22deg); pointer-events: none; transition: left .6s ease;
    }}
    .sf-specular-on [data-sf-specular]:hover::after {{ left: 145%; }}
    .sf-specular-on [data-sf-specular]:hover {{ transform: translateY(-1px); }}
    .sf-shader-on [data-sf-shader] {{ animation: sf-shader-glow 4s ease-in-out infinite; transition: transform .25s ease, box-shadow .25s ease; }}
    .sf-shader-on [data-sf-shader]:hover {{ transform: translateY(-2px); }}
    @media (prefers-reduced-motion: reduce) {{
      .sf-marquee-track, .sf-shader-on [data-sf-shader] {{ animation: none; }}
      .sf-specular-on [data-sf-specular]::after {{ transition: none; }}
    }}
    {editor_css}
  </style>
  <script src="https://unpkg.com/lucide@latest"></script>
</head>
<body class="min-h-screen bg-[var(--bg)] text-[var(--text)] {body_fx_str}">
  {sections}
  <script>{runtime_js}{editor_js}</script>
</body>
</html>"""
