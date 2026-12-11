import type { SiteBlock, SiteTheme } from '@/types/site'

function escapeHtml(val: unknown): string {
  return String(val ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;')
}

function contrastOnHex(hexColor: string): string {
  let h = (hexColor || '#6366f1').trim().replace(/^#/, '')
  if (h.length === 3) h = h.split('').map((c) => c + c).join('')
  if (h.length !== 6) return '#ffffff'
  const r = parseInt(h.slice(0, 2), 16)
  const g = parseInt(h.slice(2, 4), 16)
  const b = parseInt(h.slice(4, 6), 16)
  if (Number.isNaN(r) || Number.isNaN(g) || Number.isNaN(b)) return '#ffffff'
  const luma = 0.299 * r + 0.587 * g + 0.114 * b
  return luma > 162 ? '#0a0a0c' : '#ffffff'
}

function defaultBorder(bgHex: string): string {
  const h = (bgHex || '#090d16').trim().replace(/^#/, '')
  if (h.length === 6) {
    const r = parseInt(h.slice(0, 2), 16)
    const g = parseInt(h.slice(2, 4), 16)
    const b = parseInt(h.slice(4, 6), 16)
    if (!Number.isNaN(r)) {
      const luma = 0.299 * r + 0.587 * g + 0.114 * b
      return luma < 140 ? 'rgba(255,255,255,0.14)' : 'rgba(15,23,42,0.13)'
    }
  }
  return 'rgba(255,255,255,0.14)'
}

function renderLegacyBlock(blk: SiteBlock, theme: SiteTheme): string {
  const d = blk.data || {}
  const heroLayout = theme.heroLayout || 'centered'
  const featLayout = theme.featuresLayout || 'cards'

  if (blk.type === 'header') {
    const links = (d.links || [])
      .map((l: string) => `<a href='#sf-contact' class='text-sm text-[var(--muted)] hover:text-[var(--text)] transition'>${escapeHtml(l)}</a>`)
      .join('')
    const mobLinks = (d.links || [])
      .map((l: string) => `<a href='#sf-contact' class='block py-2 text-sm border-b border-[var(--border)]'>${escapeHtml(l)}</a>`)
      .join('')
    const uid = `leg_nav_${escapeHtml(blk.id)}`
    return `<header class='sticky top-0 z-40 border-b border-[var(--border)] bg-[var(--bg)]/90 backdrop-blur-md'><div class='mx-auto flex max-w-6xl items-center justify-between gap-4 px-4 py-3.5 sm:px-6'><div class='font-display truncate text-lg sm:text-xl font-bold tracking-tight'>${escapeHtml(d.brand)}</div><nav class='hidden md:flex items-center gap-6'>${links}</nav><div class='flex items-center gap-2'><a href='#sf-contact' data-sf-specular class='inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-4 py-2 text-xs sm:text-sm font-semibold text-[var(--on-primary)]'>${escapeHtml(d.ctaText || 'Связаться')}</a><button type='button' data-sf-menu-btn='${uid}' aria-label='Меню' class='md:hidden h-9 w-9 inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)]'><i data-lucide='menu' class='h-4 w-4'></i></button></div></div><div id='${uid}' class='hidden md:hidden border-t border-[var(--border)] px-4 py-2'>${mobLinks}</div></header>`
  }

  if (blk.type === 'hero') {
    const badge = d.badge
      ? `<div class='mb-4 inline-flex items-center rounded-full border border-[var(--border)] bg-[var(--surface)] px-3.5 py-1 font-mono text-xs uppercase tracking-wider text-[var(--primary)]'>${escapeHtml(d.badge)}</div>`
      : ''
    const secCta = d.secondaryCta
      ? `<a href='#sf-features' class='inline-flex items-center justify-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] px-6 py-3.5 text-sm font-semibold'>${escapeHtml(d.secondaryCta)}</a>`
      : ''
    const hl = d.highlight ? `<div class='mt-5 text-xs sm:text-sm text-[var(--muted)]'>${escapeHtml(d.highlight)}</div>` : ''

    if (heroLayout === 'split') {
      const heroImg = d.image ? `<img src='${escapeHtml(d.image)}' alt='' class='mb-4 h-52 w-full rounded-[calc(var(--radius)*0.7)] object-cover'>` : ''
      const rows = (d.items || [])
        .map((it: any) => `<div class='flex items-center justify-between rounded-[calc(var(--radius)*0.7)] border border-[var(--border)] bg-[var(--bg)] px-4 py-3 text-xs sm:text-sm'><span class='text-[var(--muted)]'>${escapeHtml(it.label)}</span><b class='text-[var(--primary)]'>${escapeHtml(it.value)}</b></div>`)
        .join('')
      return `<section class='relative overflow-hidden'><div data-sf-hero-canvas></div><div class='relative z-10 mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-20 grid grid-cols-1 gap-8 md:grid-cols-12 md:items-center'><div class='md:col-span-7 space-y-5'>${badge}<h1 class='font-display text-3xl sm:text-5xl font-extrabold leading-[1.06]'>${escapeHtml(d.title)}</h1><p class='text-base sm:text-lg text-[var(--muted)] max-w-xl'>${escapeHtml(d.subtitle)}</p><div class='flex flex-col sm:flex-row gap-3 pt-1'><a href='#sf-contact' data-sf-specular class='inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]'>${escapeHtml(d.primaryCta)}</a>${secCta}</div></div><div class='md:col-span-5 rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5'>${heroImg}<div class='font-mono text-xs uppercase tracking-wider text-[var(--primary)] mb-3'>${escapeHtml(d.highlight || 'Актуально')}</div><div class='space-y-2.5'>${rows}</div></div></div></section>`
    }

    if (heroLayout === 'editorial') {
      const banner = d.image ? `<div class='mt-8 overflow-hidden rounded-[var(--radius)] border border-[var(--border)]'><img src='${escapeHtml(d.image)}' alt='' class='h-60 sm:h-80 md:h-96 w-full object-cover'></div>` : ''
      return `<section class='relative overflow-hidden'><div data-sf-hero-canvas></div><div class='relative z-10 mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-16'><div class='border-b border-[var(--border)] pb-3 font-mono text-xs uppercase tracking-widest text-[var(--muted)]'>${escapeHtml(d.badge || 'Проект')}</div><h1 class='font-display mt-6 max-w-4xl text-3xl sm:text-5xl md:text-6xl font-extrabold leading-[1.04]'>${escapeHtml(d.title)}</h1><div class='mt-6 grid grid-cols-1 md:grid-cols-12 gap-6 items-end'><p class='md:col-span-8 text-base sm:text-lg text-[var(--muted)]'>${escapeHtml(d.subtitle)}</p><div class='md:col-span-4 md:text-right'><a href='#sf-contact' data-sf-specular class='inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-6 py-3.5 text-sm font-semibold text-[var(--on-primary)]'>${escapeHtml(d.primaryCta)}</a></div></div>${banner}</div></section>`
    }

    return `<section class='relative overflow-hidden px-4 py-14 sm:px-6 sm:py-24 text-center'><div data-sf-hero-canvas></div><div class='relative z-10 mx-auto max-w-3xl'>${badge}<h1 class='font-display text-3xl sm:text-5xl md:text-6xl font-extrabold leading-[1.06]'>${escapeHtml(d.title)}</h1><p class='mx-auto mt-5 max-w-2xl text-base sm:text-lg text-[var(--muted)]'>${escapeHtml(d.subtitle)}</p><div class='mt-8 flex flex-col sm:flex-row justify-center gap-3'><a href='#sf-contact' data-sf-specular class='inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--primary)] px-7 py-3.5 text-sm font-semibold text-[var(--on-primary)]'>${escapeHtml(d.primaryCta)}</a>${secCta}</div>${hl}</div></section>`
  }

  if (blk.type === 'stats') {
    const items = (d.items || [])
      .map((it: any) => `<div data-sf-spotlight class='rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5 text-center'><div class='font-display text-2xl sm:text-3xl font-extrabold text-[var(--primary)]'>${escapeHtml(it.value)}</div><div class='mt-1 text-xs sm:text-sm text-[var(--muted)]'>${escapeHtml(it.label)}</div></div>`)
      .join('')
    const title = d.title ? `<h2 class='font-display mb-8 text-center text-2xl sm:text-3xl font-bold'>${escapeHtml(d.title)}</h2>` : ''
    return `<section class='mx-auto max-w-6xl px-4 py-12 sm:px-6'>${title}<div class='grid grid-cols-2 md:grid-cols-4 gap-4'>${items}</div></section>`
  }

  if (blk.type === 'features') {
    const head = `<div class='mb-10 text-center max-w-2xl mx-auto'><h2 class='font-display text-2xl sm:text-4xl font-bold'>${escapeHtml(d.title)}</h2><p class='mt-2 text-sm sm:text-base text-[var(--muted)]'>${escapeHtml(d.subtitle)}</p></div>`
    const list = d.items || []
    if (featLayout === 'list') {
      const rows = list
        .map((it: any, i: number) => `<div class='flex flex-col sm:flex-row sm:items-center justify-between gap-2 py-5 border-b border-[var(--border)]'><div><span class='font-mono text-xs text-[var(--primary)] font-bold mr-2'>0${i + 1}</span><b class='text-base'>${escapeHtml(it.title)}</b></div><div class='text-sm text-[var(--muted)] sm:max-w-md sm:text-right'>${escapeHtml(it.description)}</div></div>`)
        .join('')
      return `<section id='sf-features' class='mx-auto max-w-5xl px-4 py-12 sm:px-6'>${head}<div class='border-t border-[var(--border)]'>${rows}</div></section>`
    }
    const cards = list
      .map((it: any, i: number) => `<div data-sf-spotlight class='rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 ${featLayout === 'bento' && i === 0 ? 'md:col-span-2' : ''}'><div class='mb-4 inline-flex h-9 w-9 items-center justify-center rounded-[calc(var(--radius)*0.6)] bg-[var(--primary)] text-[var(--on-primary)] font-mono text-xs font-bold'>0${i + 1}</div><h3 class='font-display text-lg font-bold'>${escapeHtml(it.title)}</h3><p class='mt-2 text-sm text-[var(--muted)]'>${escapeHtml(it.description)}</p></div>`)
      .join('')
    return `<section id='sf-features' class='mx-auto max-w-6xl px-4 py-12 sm:px-6'>${head}<div class='grid grid-cols-1 md:grid-cols-3 gap-5'>${cards}</div></section>`
  }

  if (blk.type === 'gallery') {
    const head = `<div class='mb-10 text-center max-w-2xl mx-auto'><h2 class='font-display text-2xl sm:text-4xl font-bold'>${escapeHtml(d.title)}</h2><p class='mt-2 text-sm sm:text-base text-[var(--muted)]'>${escapeHtml(d.subtitle)}</p></div>`
    const cards = (d.items || [])
      .map((it: any) => `<div data-sf-spotlight class='overflow-hidden rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)]'><div class='relative h-48 bg-[var(--bg)] flex items-end p-3'>${it.image ? `<img src='${escapeHtml(it.image)}' alt='' class='absolute inset-0 h-full w-full object-cover'>` : ''}<span class='relative z-10 rounded-full bg-black/70 px-3 py-1 text-xs font-semibold text-white'>${escapeHtml(it.tag)}</span></div><div class='p-5'><h3 class='font-display text-lg font-bold'>${escapeHtml(it.title)}</h3><p class='mt-1.5 text-sm text-[var(--muted)]'>${escapeHtml(it.description)}</p></div></div>`)
      .join('')
    return `<section class='mx-auto max-w-6xl px-4 py-12 sm:px-6'>${head}<div class='grid grid-cols-1 md:grid-cols-3 gap-6'>${cards}</div></section>`
  }

  if (blk.type === 'pricing') {
    const head = `<div class='mb-10 text-center max-w-2xl mx-auto'><h2 class='font-display text-2xl sm:text-4xl font-bold'>${escapeHtml(d.title)}</h2><p class='mt-2 text-sm sm:text-base text-[var(--muted)]'>${escapeHtml(d.subtitle)}</p></div>`
    const cards = (d.items || [])
      .map((p: any) => {
        const bdr = p.popular ? 'border-2 border-[var(--primary)]' : 'border border-[var(--border)]'
        const badge = p.popular ? `<span class='rounded-full bg-[var(--primary)] px-2.5 py-0.5 text-[11px] font-bold text-[var(--on-primary)]'>Хит</span>` : ''
        const feats = (p.features || []).map((f: string) => `<li>✓ ${escapeHtml(f)}</li>`).join('')
        return `<div class='rounded-[var(--radius)] ${bdr} bg-[var(--surface)] p-6 flex flex-col justify-between'><div><div class='flex items-center justify-between'><h3 class='text-lg font-bold'>${escapeHtml(p.name)}</h3>${badge}</div><div class='font-display mt-3 text-3xl font-bold'>${escapeHtml(p.price)} <span class='text-sm font-normal text-[var(--muted)]'>${escapeHtml(p.period)}</span></div><ul class='mt-5 space-y-2 text-sm text-[var(--muted)]'>${feats}</ul></div><a href='#sf-contact' class='mt-6 block text-center rounded-[var(--radius)] bg-[var(--primary)] py-3 text-sm font-semibold text-[var(--on-primary)]'>${escapeHtml(p.cta || 'Выбрать')}</a></div>`
      })
      .join('')
    return `<section id='sf-pricing' class='mx-auto max-w-6xl px-4 py-12 sm:px-6'>${head}<div class='grid grid-cols-1 md:grid-cols-3 gap-6'>${cards}</div></section>`
  }

  if (blk.type === 'testimonials') {
    const items = (d.items || [])
      .map((it: any) => `<div class='rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6'><p class='text-base italic leading-relaxed'>«${escapeHtml(it.text)}»</p><div class='mt-4 text-xs'><b class='text-sm'>${escapeHtml(it.author)}</b><div class='text-[var(--muted)]'>${escapeHtml(it.role)}</div></div></div>`)
      .join('')
    return `<section class='mx-auto max-w-5xl px-4 py-12 sm:px-6'><h2 class='font-display mb-8 text-center text-2xl sm:text-3xl font-bold'>${escapeHtml(d.title)}</h2><div class='grid grid-cols-1 md:grid-cols-2 gap-6'>${items}</div></section>`
  }

  if (blk.type === 'faq') {
    const items = (d.items || [])
      .map((it: any) => `<details class='rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-5'><summary class='cursor-pointer font-semibold'>${escapeHtml(it.q)}</summary><p class='mt-2 text-sm text-[var(--muted)]'>${escapeHtml(it.a)}</p></details>`)
      .join('')
    return `<section class='mx-auto max-w-3xl px-4 py-12 sm:px-6'><h2 class='font-display mb-8 text-center text-2xl sm:text-3xl font-bold'>${escapeHtml(d.title)}</h2><div class='space-y-3'>${items}</div></section>`
  }

  if (blk.type === 'cta') {
    return `<section class='mx-auto max-w-5xl px-4 py-12 sm:px-6'><div class='rounded-[var(--radius)] bg-[var(--primary)] p-8 sm:p-12 text-center text-[var(--on-primary)]'><h2 class='font-display text-2xl sm:text-4xl font-extrabold'>${escapeHtml(d.title)}</h2><p class='mt-2 text-sm sm:text-base opacity-90'>${escapeHtml(d.subtitle)}</p><div class='mt-6'><a href='#sf-contact' class='inline-flex items-center justify-center rounded-[var(--radius)] bg-[var(--bg)] px-7 py-3 text-sm font-bold text-[var(--text)]'>${escapeHtml(d.ctaText || 'Оставить заявку')}</a></div></div></section>`
  }

  if (blk.type === 'liquid_showcase') {
    const itemsJson = escapeHtml(JSON.stringify(d.items || []))
    return `<section class='mx-auto max-w-6xl px-4 py-12 sm:px-6'><div class='grid grid-cols-1 md:grid-cols-12 gap-8 items-center rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 sm:p-10'><div class='md:col-span-5'><div class='font-mono text-xs uppercase tracking-widest text-[var(--primary)]'>${escapeHtml(d.badge)}</div><h2 class='font-display mt-2 text-2xl sm:text-3xl font-bold'>${escapeHtml(d.title)}</h2><p class='mt-3 text-sm text-[var(--muted)]'>${escapeHtml(d.subtitle)}</p></div><div class='md:col-span-7 relative h-72 overflow-hidden rounded-[var(--radius)] border border-[var(--border)] bg-[var(--bg)]' data-sf-liquid-orbits='${itemsJson}'></div></div></section>`
  }

  if (blk.type === 'contact') {
    return `<section id='sf-contact' class='mx-auto max-w-5xl px-4 py-12 sm:px-6'><div class='grid grid-cols-1 md:grid-cols-2 gap-8'><div><h2 class='font-display text-2xl sm:text-3xl font-bold'>${escapeHtml(d.title)}</h2><p class='mt-2 text-sm text-[var(--muted)]'>${escapeHtml(d.subtitle)}</p><div class='mt-6 space-y-2 text-sm'><div>${escapeHtml(d.phone)}</div><div>${escapeHtml(d.email)}</div><div>${escapeHtml(d.address)}</div></div></div><form class='rounded-[var(--radius)] border border-[var(--border)] bg-[var(--surface)] p-6 space-y-3' onsubmit="event.preventDefault();this.querySelector('button').innerText='Заявка отправлена!'"><input type='text' placeholder='Ваше имя' required class='w-full rounded-[var(--radius)] border border-[var(--border)] bg-[var(--bg)] px-3.5 py-2.5 text-sm outline-none'><input type='text' placeholder='Телефон или Telegram' required class='w-full rounded-[var(--radius)] border border-[var(--border)] bg-[var(--bg)] px-3.5 py-2.5 text-sm outline-none'><button type='submit' class='w-full rounded-[var(--radius)] bg-[var(--primary)] py-3 text-sm font-semibold text-[var(--on-primary)]'>${escapeHtml(d.buttonText || 'Отправить')}</button></form></div></section>`
  }

  if (blk.type === 'footer') {
    const links = (d.links || []).map((l: string) => `<span>${escapeHtml(l)}</span>`).join('')
    return `<footer class='border-t border-[var(--border)] px-4 py-8 sm:px-6 text-sm'><div class='mx-auto flex max-w-6xl flex-col sm:flex-row justify-between items-center gap-4'><b>${escapeHtml(d.brand)}</b><span class='text-[var(--muted)]'>${escapeHtml(d.copyright)}</span><div class='flex gap-4 text-[var(--muted)]'>${links}</div></div></footer>`
  }

  return ''
}

function extractMetaDescription(site: { title: string; blocks: SiteBlock[] }): string {
  for (const blk of site.blocks || []) {
    if (blk.type === 'hero' && blk.data?.subtitle) {
      return String(blk.data.subtitle).trim().slice(0, 160)
    }
    if (blk.type === 'section' && typeof blk.data?.html === 'string') {
      const m = blk.data.html.match(/<p[^>]*>([\s\S]*?)<\/p>/i)
      if (m) {
        const txt = m[1].replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim()
        if (txt.length > 15) return txt.slice(0, 160)
      }
    }
  }
  return String(site.title || 'Сайт на SiteForge AI').slice(0, 160)
}

export function buildSiteDocument(
  site: { title: string; theme: SiteTheme; blocks: SiteBlock[] },
  opts: { editorMode?: boolean; selectedBlockId?: string | null; initialScrollY?: number } = {},
): string {
  const t = site.theme
  const primary = t.primaryColor || '#6366f1'
  const bg = t.bgColor || '#090d16'
  const surface = t.surfaceColor || '#111827'
  const text = t.textColor || '#f8fafc'
  const muted = t.mutedColor || '#94a3b8'
  const border = t.borderColor || defaultBorder(bg)
  const radius = t.borderRadius || '12px'
  const fontDisplay = (t.fontDisplay || 'Inter').replace(/['"]/g, '')
  const fontBody = (t.fontFamily || 'Inter, system-ui, sans-serif').split(',')[0].trim().replace(/['"]/g, '') || 'Inter'
  const fontMono = (t.fontMono || 'JetBrains Mono').replace(/['"]/g, '')
  const onPrimary = contrastOnHex(primary)
  const metaDesc = extractMetaDescription(site)
  const bodyFxClasses: string[] = []
  if ((t.buttonEffect || 'specular') !== 'classic') bodyFxClasses.push('sf-specular-on')
  if ((t.cardEffect || 'spotlight') === 'shader') bodyFxClasses.push('sf-shader-on')
  const bodyFxStr = bodyFxClasses.join(' ')

  const sections = (site.blocks || [])
    .map((blk) => {
      const inner = blk.type === 'section' && typeof blk.data?.html === 'string'
        ? blk.data.html
        : renderLegacyBlock(blk, t)
      if (!inner) return ''
      const label = escapeHtml(blk.data?.name || blk.data?.category || blk.type)
      if (opts.editorMode) {
        const cls = blk.id === opts.selectedBlockId ? 'sf-edit-wrap is-selected' : 'sf-edit-wrap'
        return `<div data-block-id='${escapeHtml(blk.id)}' data-block-label='${label}' class='${cls}'>${inner}</div>`
      }
      return `<div data-block-id='${escapeHtml(blk.id)}'>${inner}</div>`
    })
    .join('\n')

  const fontsUrl =
    'https://fonts.googleapis.com/css2?' +
    'family=Cormorant+Garamond:wght@600;700&' +
    'family=Golos+Text:wght@400;500;600;700&' +
    'family=Inter:wght@400;500;600;700;800&' +
    'family=JetBrains+Mono:wght@400;600;700&' +
    'family=Manrope:wght@400;600;700&' +
    'family=Onest:wght@400;600;700&' +
    'family=Oswald:wght@500;700&' +
    'family=Playfair+Display:wght@600;700&' +
    'family=Unbounded:wght@500;700;800&display=swap'

  const editorCss = opts.editorMode
    ? `
    .sf-edit-wrap { position: relative; cursor: pointer; transition: outline .12s ease; }
    .sf-edit-wrap:hover { outline: 2px dashed rgba(99,102,241,0.7); outline-offset: -2px; }
    .sf-edit-wrap.is-selected { outline: 2px solid #6366f1; outline-offset: -2px; box-shadow: inset 0 0 0 3px rgba(99,102,241,0.16); }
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
    `
    : ''

  const runtimeJs = `
(function(){
  if (window.lucide && window.lucide.createIcons) { window.lucide.createIcons(); }
  document.querySelectorAll('[data-sf-menu-btn]').forEach(function(btn){
    btn.addEventListener('click', function(e){
      e.preventDefault();
      var target = document.getElementById(btn.getAttribute('data-sf-menu-btn'));
      if (target) target.classList.toggle('hidden');
    });
  });

  var heroFx = ${JSON.stringify(t.heroEffect || 'none')};
  var primary = ${JSON.stringify(primary)};
  if (heroFx && heroFx !== 'none') {
    document.querySelectorAll('[data-sf-hero-canvas]').forEach(function(host){
      var fxLayer = host;
      if (host.tagName !== 'DIV' || host.children.length > 0) {
        if (window.getComputedStyle(host).position === 'static') host.style.position = 'relative';
        host.style.overflow = 'hidden';
        fxLayer = document.createElement('div');
        fxLayer.style.cssText = 'position:absolute;inset:0;pointer-events:none;overflow:hidden;z-index:0;';
        host.insertBefore(fxLayer, host.firstChild);
        Array.from(host.children).forEach(function(ch){
          if (ch !== fxLayer && ch.tagName !== 'SCRIPT') {
            if (window.getComputedStyle(ch).position === 'static') ch.style.position = 'relative';
            ch.style.zIndex = ch.style.zIndex || '1';
          }
        });
      } else {
        fxLayer.style.position = 'absolute'; fxLayer.style.inset = '0'; fxLayer.style.pointerEvents = 'none'; fxLayer.style.overflow = 'hidden'; fxLayer.style.zIndex = '0';
      }
      if (heroFx === 'aurora' || heroFx === 'aurora-particles') {
        var g = document.createElement('div');
        g.style.cssText = 'position:absolute;inset:-25%;background:radial-gradient(circle at 25% 20%, ' + primary + '33, transparent 50%), radial-gradient(circle at 80% 45%, #06b6d428, transparent 50%);filter:blur(40px);pointer-events:none;';
        fxLayer.appendChild(g);
      }
      if (heroFx === 'particles' || heroFx === 'aurora-particles') {
        var cvs = document.createElement('canvas');
        cvs.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;opacity:0.6;';
        fxLayer.appendChild(cvs);
        var ctx = cvs.getContext('2d');
        var pts = Array.from({length: 28}, function(){ return {x: Math.random(), y: Math.random(), vx: (Math.random()-0.5)*0.0008, vy: (Math.random()-0.5)*0.0008, r: 1 + Math.random()*1.8}; });
        function drawP(){
          if (!cvs.parentNode || !ctx) return;
          var w = cvs.width = cvs.offsetWidth || 800, h = cvs.height = cvs.offsetHeight || 400;
          ctx.clearRect(0,0,w,h); ctx.fillStyle = primary;
          pts.forEach(function(p){ p.x=(p.x+p.vx+1)%1; p.y=(p.y+p.vy+1)%1; ctx.beginPath(); ctx.arc(p.x*w,p.y*h,p.r,0,Math.PI*2); ctx.fill(); });
          requestAnimationFrame(drawP);
        }
        requestAnimationFrame(drawP);
      }
      if (heroFx === 'liquid-circles') {
        var lc = document.createElement('canvas');
        lc.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;opacity:0.45;';
        fxLayer.appendChild(lc);
        var lctx = lc.getContext('2d'), t0 = 0;
        function drawL(){
          if (!lc.parentNode || !lctx) return;
          var w = lc.width = lc.offsetWidth || 800, h = lc.height = lc.offsetHeight || 400;
          t0 += 0.015; lctx.clearRect(0,0,w,h);
          for (var i=0; i<5; i++) {
            lctx.beginPath(); lctx.arc(w*(0.2+i*0.16)+Math.sin(t0+i)*35, h*0.5+Math.cos(t0*0.8+i)*35, 42+(i%2)*18, 0, Math.PI*2);
            lctx.strokeStyle = primary + '88'; lctx.lineWidth = 2; lctx.stroke();
          }
          requestAnimationFrame(drawL);
        }
        requestAnimationFrame(drawL);
      }
    });
  }

  document.querySelectorAll('[data-sf-liquid-orbits]').forEach(function(box){
    var items = [];
    try { items = JSON.parse(box.getAttribute('data-sf-liquid-orbits') || '[]'); } catch(e){}
    box.style.display='flex'; box.style.flexWrap='wrap'; box.style.alignItems='center'; box.style.justifyContent='center'; box.style.gap='14px'; box.style.padding='20px';
    items.forEach(function(it){
      var el = document.createElement('div');
      el.style.cssText = 'width:88px;height:88px;border-radius:999px;border:2px solid '+(it.color||primary)+';display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:700;font-size:12px;transition:transform .25s ease;';
      el.innerHTML = '<span>'+(it.label||'')+'</span><span style="font-size:10px;opacity:.65;">'+(it.sub||'')+'</span>';
      box.appendChild(el);
    });
  });

  if (${JSON.stringify(t.cardEffect || 'spotlight')} !== 'none') {
    document.querySelectorAll('[data-sf-spotlight], [data-sf-shader]').forEach(function(card){
      card.addEventListener('mousemove', function(ev){
        var r = card.getBoundingClientRect();
        card.style.backgroundImage = 'radial-gradient(280px circle at '+(ev.clientX-r.left)+'px '+(ev.clientY-r.top)+'px, '+primary+'18, transparent 70%)';
      });
      card.addEventListener('mouseleave', function(){ card.style.backgroundImage = ''; });
    });
  }
})();
`

  const editorJs = opts.editorMode
    ? `
(function(){
  var scrollY = ${Number(opts.initialScrollY || 0)};
  if (scrollY > 0) window.scrollTo(0, scrollY);
  window.addEventListener('scroll', function(){
    window.parent.postMessage({ type: 'siteforge:scroll', y: window.scrollY }, '*');
  }, { passive: true });

  document.addEventListener('click', function(e){
    var link = e.target.closest('a[href]');
    if (link) e.preventDefault();
    var wrap = e.target.closest('[data-block-id]');
    if (wrap) {
      document.querySelectorAll('.sf-edit-wrap').forEach(function(el){ el.classList.remove('is-selected'); });
      wrap.classList.add('is-selected');
      window.parent.postMessage({ type: 'siteforge:select', blockId: wrap.getAttribute('data-block-id') }, '*');
    }
  }, true);

  document.addEventListener('dblclick', function(e){
    var wrap = e.target.closest('[data-block-id]');
    if (!wrap) return;
    var el = e.target.closest('h1,h2,h3,h4,p,a,button,summary,blockquote,li,span');
    if (!el || !wrap.contains(el) || el.closest('script, style, svg')) return;
    var hasChildText = Array.from(el.children).some(function(ch){
      return ch.tagName !== 'I' && ch.tagName !== 'SVG' && ch.tagName !== 'BR' && (ch.textContent || '').trim().length > 0;
    });
    if (hasChildText) return;
    var candidates = Array.from(wrap.querySelectorAll('h1,h2,h3,h4,p,a,button,summary,blockquote,li,span,div')).filter(function(node){
      if (node.closest('script, style, svg')) return false;
      var childTxt = Array.from(node.children).some(function(ch){
        return ch.tagName !== 'I' && ch.tagName !== 'SVG' && ch.tagName !== 'BR' && (ch.textContent || '').trim().length > 0;
      });
      if (childTxt) return false;
      var own = (node.textContent || '').replace(/\\s+/g, ' ').trim();
      return node.hasAttribute('data-sf-slot') || (own.length > 0 && own.length <= 420);
    });
    var slotIndex = candidates.indexOf(el);
    if (slotIndex === -1 || slotIndex >= 28) return;
    e.preventDefault();
    e.stopPropagation();
    el.setAttribute('contenteditable', 'true');
    el.style.outline = '2px solid #818cf8';
    el.style.outlineOffset = '2px';
    el.style.borderRadius = '4px';
    el.focus();
    var finishEdit = function(){
      el.removeAttribute('contenteditable');
      el.style.outline = '';
      el.style.outlineOffset = '';
      window.parent.postMessage({
        type: 'siteforge:inlineEdit',
        blockId: wrap.getAttribute('data-block-id'),
        slotIndex: slotIndex,
        text: (el.textContent || '').replace(/\\s+/g, ' ').trim()
      }, '*');
      el.removeEventListener('blur', finishEdit);
      el.removeEventListener('keydown', onKey);
    };
    var onKey = function(ev){
      if (ev.key === 'Enter' && el.tagName !== 'P') {
        ev.preventDefault();
        el.blur();
      } else if (ev.key === 'Escape') {
        el.blur();
      }
    };
    el.addEventListener('blur', finishEdit);
    el.addEventListener('keydown', onKey);
  }, true);

  window.addEventListener('message', function(e){
    if (!e.data) return;
    if (e.data.type === 'siteforge:highlight') {
      document.querySelectorAll('.sf-edit-wrap').forEach(function(el){ el.classList.remove('is-selected'); });
      var target = document.querySelector('[data-block-id="' + e.data.blockId + '"]');
      if (target) {
        target.classList.add('is-selected');
        target.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      }
    }
    if (e.data.type === 'siteforge:theme' && e.data.vars) {
      var root = document.documentElement.style;
      Object.keys(e.data.vars).forEach(function(k){ root.setProperty(k, e.data.vars[k]); });
    }
  });
})();
`
    : ''

  return `<!doctype html>
<html lang="ru" class="scroll-smooth">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>${escapeHtml(site.title)}</title>
  <meta name="description" content="${escapeHtml(metaDesc)}">
  <meta property="og:title" content="${escapeHtml(site.title)}">
  <meta property="og:description" content="${escapeHtml(metaDesc)}">
  <meta property="og:type" content="website">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="${fontsUrl}" rel="stylesheet">
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          colors: {
            primary: 'var(--primary)',
            secondary: 'var(--surface)',
            surface: 'var(--surface)',
            bg: 'var(--bg)',
            ink: 'var(--text)',
            muted: 'var(--muted)'
          },
          fontFamily: {
            display: ['var(--font-display)', 'Inter', 'sans-serif'],
            sans: ['var(--font-body)', 'Inter', 'system-ui', 'sans-serif'],
            mono: ['var(--font-mono)', 'JetBrains Mono', 'monospace']
          }
        }
      }
    };
  </script>
  <style>
    :root {
      --primary: ${escapeHtml(primary)};
      --on-primary: ${escapeHtml(onPrimary)};
      --bg: ${escapeHtml(bg)};
      --surface: ${escapeHtml(surface)};
      --text: ${escapeHtml(text)};
      --muted: ${escapeHtml(muted)};
      --border: ${escapeHtml(border)};
      --radius: ${escapeHtml(radius)};
      --font-display: '${escapeHtml(fontDisplay)}', Georgia, sans-serif;
      --font-body: '${escapeHtml(fontBody)}', Inter, system-ui, sans-serif;
      --font-mono: '${escapeHtml(fontMono)}', ui-monospace, monospace;
    }
    *, *::before, *::after { box-sizing: border-box; }
    html, body {
      margin: 0;
      padding: 0;
      background-color: var(--bg);
      color: var(--text);
      font-family: var(--font-body);
      overflow-x: hidden;
      -webkit-font-smoothing: antialiased;
    }
    img { max-width: 100%; }
    .font-display { font-family: var(--font-display); }
    .font-mono { font-family: var(--font-mono); }
    @keyframes sf-marquee { 0% { transform: translateX(0); } 100% { transform: translateX(-50%); } }
    @keyframes sf-shader-glow {
      0%, 100% { box-shadow: 0 0 0 1px color-mix(in srgb, var(--primary) 30%, transparent), 0 10px 28px -12px color-mix(in srgb, var(--primary) 22%, transparent); }
      50% { box-shadow: 0 0 0 1px color-mix(in srgb, var(--primary) 68%, #06b6d4), 0 14px 36px -10px color-mix(in srgb, var(--primary) 36%, transparent); }
    }
    .sf-marquee-track { display: flex; width: max-content; animation: sf-marquee 26s linear infinite; }
    .sf-marquee-track:hover { animation-play-state: paused; }
    .sf-specular-on [data-sf-specular] { position: relative; overflow: hidden; transition: transform .2s ease, filter .2s ease; }
    .sf-specular-on [data-sf-specular]::after {
      content: ""; position: absolute; top: -40%; bottom: -40%; left: -120%; width: 55%;
      background: linear-gradient(110deg, transparent 20%, rgba(255,255,255,0.34) 50%, transparent 80%);
      transform: skewX(-22deg); pointer-events: none; transition: left .6s ease;
    }
    .sf-specular-on [data-sf-specular]:hover::after { left: 145%; }
    .sf-specular-on [data-sf-specular]:hover { transform: translateY(-1px); }
    .sf-shader-on [data-sf-shader] { animation: sf-shader-glow 4s ease-in-out infinite; transition: transform .25s ease, box-shadow .25s ease; }
    .sf-shader-on [data-sf-shader]:hover { transform: translateY(-2px); }
    @media (prefers-reduced-motion: reduce) {
      .sf-marquee-track, .sf-shader-on [data-sf-shader] { animation: none; }
      .sf-specular-on [data-sf-specular]::after { transition: none; }
    }
    ${editorCss}
  </style>
  <script src="https://unpkg.com/lucide@latest"></script>
</head>
<body class="min-h-screen bg-[var(--bg)] text-[var(--text)] ${bodyFxStr}">
  ${sections}
  <script>${runtimeJs}${editorJs}</script>
</body>
</html>`
}
