import html
from typing import Any


def _e(val: Any) -> str:
    return html.escape(str(val or ""))


def _render_block(blk: dict[str, Any], theme: dict[str, Any]) -> str:
    btype = blk.get("type", "")
    d = blk.get("data", {})
    hero_layout = theme.get("heroLayout", "centered")
    feat_layout = theme.get("featuresLayout", "cards")

    if btype == "header":
        links = "".join(f"<a href='#sf-sec'>{_e(l)}</a>" for l in (d.get("links") or []))
        return (
            f"<header class='sf-header'><div class='sf-wrap sf-header-in'>"
            f"<div class='sf-brand'>{_e(d.get('brand'))}</div>"
            f"<nav class='sf-nav'>{links}</nav>"
            f"<a href='#sf-contact' class='sf-btn'>{_e(d.get('ctaText') or 'Связаться')}</a>"
            f"</div></header>"
        )

    if btype == "hero":
        badge = f"<div class='sf-badge'>{_e(d.get('badge'))}</div>" if d.get("badge") else ""
        sec_cta = (
            f"<a href='#sf-features' class='sf-btn-outline'>{_e(d.get('secondaryCta'))}</a>"
            if d.get("secondaryCta")
            else ""
        )
        hl = f"<div class='sf-hl'>{_e(d.get('highlight'))}</div>" if d.get("highlight") else ""
        if hero_layout == "split":
            return (
                f"<section class='sf-hero'><div class='sf-wrap sf-hero-split'>"
                f"<div>{badge}<h1>{_e(d.get('title'))}</h1><p class='sf-sub'>{_e(d.get('subtitle'))}</p>"
                f"<div class='sf-actions'><a href='#sf-contact' class='sf-btn'>{_e(d.get('primaryCta'))}</a>{sec_cta}</div></div>"
                f"<div class='sf-card sf-hero-box'><div class='sf-tag'>Фокус</div><h3>{_e(d.get('highlight') or d.get('primaryCta'))}</h3>"
                f"<div class='sf-mini-grid'><div class='sf-mini'><b>24/7</b><span>Заявки</span></div><div class='sf-mini'><b>100%</b><span>Под ключ</span></div></div></div>"
                f"</div></section>"
            )
        if hero_layout == "editorial":
            return (
                f"<section class='sf-hero'><div class='sf-wrap'>"
                f"<div class='sf-ed-top'>{_e(d.get('badge') or 'Проект')}</div>"
                f"<h1 class='sf-ed-h1'>{_e(d.get('title'))}</h1>"
                f"<div class='sf-ed-row'><p class='sf-sub'>{_e(d.get('subtitle'))}</p>"
                f"<a href='#sf-contact' class='sf-btn'>{_e(d.get('primaryCta'))}</a></div>"
                f"</div></section>"
            )
        return (
            f"<section class='sf-hero sf-center'><div class='sf-wrap sf-narrow'>"
            f"{badge}<h1>{_e(d.get('title'))}</h1><p class='sf-sub'>{_e(d.get('subtitle'))}</p>"
            f"<div class='sf-actions sf-actions-center'><a href='#sf-contact' class='sf-btn'>{_e(d.get('primaryCta'))}</a>{sec_cta}</div>"
            f"{hl}</div></section>"
        )

    if btype == "stats":
        items = "".join(
            f"<div class='sf-card sf-center'><div class='sf-stat-val'>{_e(it.get('value'))}</div><div class='sf-muted'>{_e(it.get('label'))}</div></div>"
            for it in (d.get("items") or [])
        )
        title = f"<h2 class='sf-h2 sf-center'>{_e(d.get('title'))}</h2>" if d.get("title") else ""
        return f"<section class='sf-sec'><div class='sf-wrap'>{title}<div class='sf-grid-4'>{items}</div></div></section>"

    if btype == "features":
        head = f"<div class='sf-head'><h2 class='sf-h2'>{_e(d.get('title'))}</h2><p class='sf-muted'>{_e(d.get('subtitle'))}</p></div>"
        items_list = d.get("items") or []
        if feat_layout == "list":
            rows = "".join(
                f"<div class='sf-list-row'><div><span class='sf-num'>0{i+1}</span> <b>{_e(it.get('title'))}</b></div>"
                f"<div class='sf-muted'>{_e(it.get('description'))}</div></div>"
                for i, it in enumerate(items_list)
            )
            return f"<section id='sf-features' class='sf-sec'><div class='sf-wrap'>{head}<div class='sf-list'>{rows}</div></div></section>"
        cards = "".join(
            f"<div class='sf-card {'sf-span-2' if feat_layout == 'bento' and i == 0 else ''}'>"
            f"<div class='sf-pill-num'>0{i+1}</div><h3>{_e(it.get('title'))}</h3><p class='sf-muted'>{_e(it.get('description'))}</p></div>"
            for i, it in enumerate(items_list)
        )
        return f"<section id='sf-features' class='sf-sec'><div class='sf-wrap'>{head}<div class='sf-grid-3'>{cards}</div></div></section>"

    if btype == "gallery":
        head = f"<div class='sf-head'><h2 class='sf-h2'>{_e(d.get('title'))}</h2><p class='sf-muted'>{_e(d.get('subtitle'))}</p></div>"
        cards = "".join(
            f"<div class='sf-card'><div class='sf-gal-img'><span>{_e(it.get('tag'))}</span></div>"
            f"<h3>{_e(it.get('title'))}</h3><p class='sf-muted'>{_e(it.get('description'))}</p></div>"
            for it in (d.get("items") or [])
        )
        return f"<section class='sf-sec'><div class='sf-wrap'>{head}<div class='sf-grid-3'>{cards}</div></div></section>"

    if btype == "pricing":
        head = f"<div class='sf-head'><h2 class='sf-h2'>{_e(d.get('title'))}</h2><p class='sf-muted'>{_e(d.get('subtitle'))}</p></div>"
        cards = []
        for p in d.get("items") or []:
            pop_cls = " sf-popular" if p.get("popular") else ""
            pop_tag = "<span class='sf-pop-badge'>Популярный</span>" if p.get("popular") else ""
            feats = "".join(f"<li>✓ {_e(f)}</li>" for f in (p.get("features") or []))
            cards.append(
                f"<div class='sf-card sf-price-card{pop_cls}'><div><div class='sf-price-top'><h3>{_e(p.get('name'))}</h3>{pop_tag}</div>"
                f"<div class='sf-price'><b>{_e(p.get('price'))}</b><span class='sf-muted'>{_e(p.get('period'))}</span></div>"
                f"<ul class='sf-feats'>{feats}</ul></div><a href='#sf-contact' class='sf-btn sf-btn-full'>{_e(p.get('cta') or 'Выбрать')}</a></div>"
            )
        return f"<section class='sf-sec'><div class='sf-wrap'>{head}<div class='sf-grid-3'>{''.join(cards)}</div></div></section>"

    if btype == "testimonials":
        items = "".join(
            f"<div class='sf-card'><p class='sf-quote'>«{_e(it.get('text'))}»</p><div class='sf-author'><b>{_e(it.get('author'))}</b><div class='sf-muted'>{_e(it.get('role'))}</div></div></div>"
            for it in (d.get("items") or [])
        )
        return f"<section class='sf-sec'><div class='sf-wrap'><h2 class='sf-h2 sf-center'>{_e(d.get('title'))}</h2><div class='sf-grid-2'>{items}</div></div></section>"

    if btype == "faq":
        items = "".join(
            f"<details class='sf-faq'><summary>{_e(it.get('q'))}</summary><p class='sf-muted'>{_e(it.get('a'))}</p></details>"
            for it in (d.get("items") or [])
        )
        return f"<section class='sf-sec'><div class='sf-wrap sf-narrow'><h2 class='sf-h2 sf-center'>{_e(d.get('title'))}</h2>{items}</div></section>"

    if btype == "cta":
        return (
            f"<section class='sf-sec'><div class='sf-wrap'><div class='sf-cta-box'>"
            f"<h2>{_e(d.get('title'))}</h2><p>{_e(d.get('subtitle'))}</p>"
            f"<a href='#sf-contact' class='sf-btn-white'>{_e(d.get('ctaText') or 'Оставить заявку')}</a></div></div></section>"
        )

    if btype == "contact":
        return (
            f"<section id='sf-contact' class='sf-sec'><div class='sf-wrap sf-grid-2'>"
            f"<div><h2 class='sf-h2'>{_e(d.get('title'))}</h2><p class='sf-muted'>{_e(d.get('subtitle'))}</p>"
            f"<div class='sf-contacts'><div>{_e(d.get('phone'))}</div><div>{_e(d.get('email'))}</div><div>{_e(d.get('address'))}</div></div></div>"
            f"<form class='sf-card sf-form' onsubmit=\"event.preventDefault();this.querySelector('button').innerText='Заявка отправлена!'\">"
            f"<input type='text' placeholder='Ваше имя' required>"
            f"<input type='text' placeholder='Телефон или Telegram' required>"
            f"<button type='submit' class='sf-btn sf-btn-full'>{_e(d.get('buttonText') or 'Отправить')}</button></form>"
            f"</div></section>"
        )

    if btype == "liquid_showcase":
        orbs = "".join(
            f"<div class='sf-orb' style='border-color:{_e(it.get('color') or theme.get('primaryColor'))}'>{_e(it.get('label'))}</div>"
            for it in (d.get("items") or [])
        )
        return (
            f"<section class='sf-sec'><div class='sf-wrap sf-card sf-grid-2'>"
            f"<div><div class='sf-badge'>{_e(d.get('badge'))}</div><h2 class='sf-h2'>{_e(d.get('title'))}</h2><p class='sf-muted'>{_e(d.get('subtitle'))}</p></div>"
            f"<div class='sf-orb-wrap'>{orbs}</div></div></section>"
        )

    if btype == "footer":
        links = "".join(f"<span>{_e(l)}</span>" for l in (d.get("links") or []))
        return (
            f"<footer class='sf-footer'><div class='sf-wrap sf-footer-in'>"
            f"<b>{_e(d.get('brand'))}</b><span class='sf-muted'>{_e(d.get('copyright'))}</span><div class='sf-foot-links'>{links}</div>"
            f"</div></footer>"
        )

    return ""


def render_site_html(site: dict[str, Any]) -> str:
    t = site["theme"]
    sections = "".join(_render_block(b, t) for b in site["blocks"])
    css = f"""
    :root {{
      --primary: {_e(t.get('primaryColor', '#6366f1'))};
      --bg: {_e(t.get('bgColor', '#090d16'))};
      --surface: {_e(t.get('surfaceColor', '#111827'))};
      --text: {_e(t.get('textColor', '#f8fafc'))};
      --muted: {_e(t.get('mutedColor', '#94a3b8'))};
      --radius: {_e(t.get('borderRadius', '16px'))};
    }}
    * {{ box-sizing: border-box; }}
    html, body {{ margin: 0; padding: 0; background: var(--bg); color: var(--text); font-family: {_e(t.get('fontFamily', 'Inter, sans-serif'))}; overflow-x: hidden; line-height: 1.5; }}
    a {{ color: inherit; text-decoration: none; }}
    .sf-wrap {{ max-width: 1120px; margin: 0 auto; padding: 0 20px; }}
    .sf-narrow {{ max-width: 820px; }}
    .sf-center {{ text-align: center; }}
    .sf-muted {{ color: var(--muted); font-size: 15px; }}
    .sf-header {{ border-bottom: 1px solid rgba(255,255,255,0.08); padding: 14px 0; }}
    .sf-header-in {{ display: flex; align-items: center; justify-content: space-between; gap: 16px; }}
    .sf-brand {{ font-weight: 800; font-size: 20px; }}
    .sf-nav {{ display: flex; gap: 24px; font-size: 14px; color: var(--muted); }}
    .sf-btn {{ display: inline-flex; align-items: center; justify-content: center; background: var(--primary); color: #fff; font-weight: 600; font-size: 14px; padding: 12px 24px; border-radius: var(--radius); border: none; cursor: pointer; }}
    .sf-btn-full {{ width: 100%; }}
    .sf-btn-outline {{ display: inline-flex; align-items: center; justify-content: center; background: var(--surface); border: 1px solid rgba(255,255,255,0.16); padding: 12px 24px; border-radius: var(--radius); font-weight: 600; font-size: 14px; }}
    .sf-btn-white {{ display: inline-block; margin-top: 24px; background: #fff; color: #0f172a; font-weight: 700; padding: 14px 28px; border-radius: var(--radius); }}
    .sf-hero {{ padding: 80px 0; }}
    .sf-hero h1 {{ font-size: clamp(30px, 5vw, 56px); line-height: 1.08; margin: 16px 0; font-weight: 800; letter-spacing: -0.02em; }}
    .sf-sub {{ font-size: 18px; color: var(--muted); max-width: 640px; margin: 0 auto; }}
    .sf-badge {{ display: inline-block; background: var(--surface); color: var(--primary); font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; padding: 6px 14px; border-radius: 999px; }}
    .sf-actions {{ display: flex; flex-wrap: wrap; gap: 12px; margin-top: 28px; }}
    .sf-actions-center {{ justify-content: center; }}
    .sf-hl {{ margin-top: 20px; font-size: 13px; color: var(--muted); }}
    .sf-hero-split {{ display: grid; grid-template-columns: 1.3fr 1fr; gap: 36px; align-items: center; }}
    .sf-hero-split .sf-sub {{ margin: 0; }}
    .sf-ed-top {{ border-bottom: 1px solid var(--surface); padding-bottom: 12px; font-size: 12px; text-transform: uppercase; letter-spacing: 0.1em; color: var(--muted); }}
    .sf-ed-h1 {{ max-width: 860px; }}
    .sf-ed-row {{ display: flex; align-items: flex-end; justify-content: space-between; gap: 24px; margin-top: 20px; }}
    .sf-ed-row .sf-sub {{ margin: 0; }}
    .sf-sec {{ padding: 56px 0; }}
    .sf-head {{ text-align: center; margin-bottom: 40px; }}
    .sf-h2 {{ font-size: clamp(24px, 3.5vw, 36px); font-weight: 800; margin: 0 0 10px; }}
    .sf-grid-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }}
    .sf-grid-3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }}
    .sf-grid-2 {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 24px; align-items: start; }}
    .sf-span-2 {{ grid-column: span 2; }}
    .sf-card {{ background: var(--surface); border-radius: var(--radius); padding: 24px; border: 1px solid rgba(255,255,255,0.06); }}
    .sf-card h3 {{ margin: 0 0 8px; font-size: 18px; }}
    .sf-stat-val {{ font-size: 32px; font-weight: 800; color: var(--primary); }}
    .sf-pill-num {{ width: 38px; height: 38px; border-radius: 10px; background: var(--primary); color: #fff; font-weight: 700; display: flex; align-items: center; justify-content: center; margin-bottom: 16px; font-size: 13px; }}
    .sf-list {{ max-width: 820px; margin: 0 auto; }}
    .sf-list-row {{ display: flex; justify-content: space-between; gap: 20px; padding: 18px 0; border-bottom: 1px solid var(--surface); }}
    .sf-num {{ color: var(--primary); font-weight: 700; margin-right: 8px; }}
    .sf-gal-img {{ height: 130px; border-radius: calc(var(--radius) - 4px); background: linear-gradient(135deg, rgba(99,102,241,0.25), rgba(99,102,241,0.6)); display: flex; align-items: flex-end; padding: 12px; margin-bottom: 14px; font-size: 12px; font-weight: 600; }}
    .sf-price-card {{ display: flex; flex-direction: column; justify-content: space-between; }}
    .sf-popular {{ border: 2px solid var(--primary); }}
    .sf-price-top {{ display: flex; justify-content: space-between; align-items: center; }}
    .sf-pop-badge {{ background: var(--primary); color: #fff; font-size: 11px; padding: 3px 10px; border-radius: 999px; font-weight: 600; }}
    .sf-price {{ margin: 16px 0; font-size: 30px; }}
    .sf-feats {{ list-style: none; padding: 0; margin: 0 0 24px; font-size: 14px; display: grid; gap: 8px; }}
    .sf-quote {{ font-style: italic; font-size: 16px; margin: 0 0 16px; }}
    .sf-faq {{ background: var(--surface); border-radius: var(--radius); padding: 16px 20px; margin-bottom: 10px; }}
    .sf-faq summary {{ font-weight: 600; cursor: pointer; }}
    .sf-cta-box {{ background: var(--primary); color: #fff; border-radius: var(--radius); padding: 48px 28px; text-align: center; }}
    .sf-cta-box h2 {{ margin: 0 0 10px; font-size: clamp(24px, 4vw, 36px); }}
    .sf-contacts {{ margin-top: 20px; display: grid; gap: 8px; font-size: 14px; }}
    .sf-form {{ display: grid; gap: 12px; }}
    .sf-form input {{ width: 100%; padding: 12px 14px; border-radius: var(--radius); border: 1px solid rgba(255,255,255,0.14); background: rgba(0,0,0,0.18); color: inherit; font-size: 14px; }}
    .sf-orb-wrap {{ display: flex; flex-wrap: wrap; gap: 12px; justify-content: center; }}
    .sf-orb {{ width: 92px; height: 92px; border-radius: 999px; border: 2px solid var(--primary); display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 13px; }}
    .sf-footer {{ border-top: 1px solid var(--surface); padding: 32px 0; font-size: 14px; }}
    .sf-footer-in {{ display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap; }}
    .sf-foot-links {{ display: flex; gap: 16px; color: var(--muted); }}
    .sf-mini-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 16px; }}
    .sf-mini {{ background: var(--bg); padding: 12px; border-radius: calc(var(--radius) - 4px); font-size: 12px; }}
    .sf-mini span {{ display: block; color: var(--muted); }}
    @media (max-width: 768px) {{
      .sf-nav {{ display: none; }}
      .sf-hero {{ padding: 48px 0; }}
      .sf-sec {{ padding: 36px 0; }}
      .sf-hero-split, .sf-grid-3, .sf-grid-2, .sf-ed-row, .sf-list-row {{ grid-template-columns: 1fr; flex-direction: column; align-items: stretch; }}
      .sf-grid-4 {{ grid-template-columns: repeat(2, 1fr); }}
      .sf-span-2 {{ grid-column: span 1; }}
    }}
    """
    return (
        f"<!doctype html><html lang='ru'><head><meta charset='utf-8'>"
        f"<meta name='viewport' content='width=device-width, initial-scale=1.0'>"
        f"<title>{_e(site['title'])}</title>"
        f"<link href='https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap' rel='stylesheet'>"
        f"<style>{css}</style></head><body>{sections}</body></html>"
    )
