export interface EditableTextSlot {
  index: number
  tag: string
  label: string
  text: string
  href?: string
}

export interface EditableImageSlot {
  index: number
  src: string
  alt: string
}

const TEXT_SELECTORS = 'h1,h2,h3,h4,p,a,button,summary,blockquote,li,span,div'

const TAG_LABELS: Record<string, string> = {
  H1: 'Главный заголовок',
  H2: 'Заголовок секции',
  H3: 'Подзаголовок',
  H4: 'Заголовок',
  P: 'Текст',
  A: 'Ссылка / кнопка',
  BUTTON: 'Кнопка',
  SUMMARY: 'Вопрос',
  BLOCKQUOTE: 'Цитата',
  LI: 'Пункт списка',
}

function getDirectLeafElements(doc: Document): HTMLElement[] {
  const candidates = Array.from(doc.body.querySelectorAll<HTMLElement>(TEXT_SELECTORS))
  return candidates.filter((el) => {
    if (el.closest('script, style, svg')) return false
    const hasChildTextEl = Array.from(el.children).some((ch) => {
      const tag = ch.tagName
      if (tag === 'I' || tag === 'SVG' || tag === 'BR') return false
      return (ch.textContent || '').trim().length > 0
    })
    if (hasChildTextEl) return false
    const ownText = (el.textContent || '').replace(/\s+/g, ' ').trim()
    if (el.hasAttribute('data-sf-slot')) return true
    return ownText.length > 0 && ownText.length <= 420
  })
}

export function extractEditableFields(html: string): {
  texts: EditableTextSlot[]
  images: EditableImageSlot[]
} {
  if (typeof DOMParser === 'undefined' || !html) {
    return { texts: [], images: [] }
  }
  const parser = new DOMParser()
  const doc = parser.parseFromString(html, 'text/html')

  const textEls = getDirectLeafElements(doc)
  const texts: EditableTextSlot[] = textEls.slice(0, 28).map((el, idx) => {
    const tag = el.tagName
    const text = (el.textContent || '').replace(/\s+/g, ' ').trim()
    const href = tag === 'A' ? el.getAttribute('href') || '' : undefined
    return {
      index: idx,
      tag,
      label: TAG_LABELS[tag] || 'Элемент текста',
      text,
      href,
    }
  })

  const imgEls = Array.from(doc.body.querySelectorAll<HTMLImageElement>('img'))
  const images: EditableImageSlot[] = imgEls.map((img, idx) => ({
    index: idx,
    src: img.getAttribute('src') || '',
    alt: img.getAttribute('alt') || `Изображение ${idx + 1}`,
  }))

  return { texts, images }
}

export function applyTextUpdate(
  html: string,
  slotIndex: number,
  newText: string,
  newHref?: string,
): string {
  if (typeof DOMParser === 'undefined' || !html) return html
  const parser = new DOMParser()
  const doc = parser.parseFromString(html, 'text/html')
  const textEls = getDirectLeafElements(doc)
  const target = textEls[slotIndex]
  if (!target) return html

  const icons = Array.from(target.querySelectorAll('i, svg')).map((n) => n.cloneNode(true))
  target.textContent = newText
  if (newText.trim().length === 0) {
    target.setAttribute('data-sf-slot', '1')
  } else {
    target.removeAttribute('data-sf-slot')
  }
  if (icons.length > 0) {
    target.appendChild(doc.createTextNode(' '))
    icons.forEach((ic) => target.appendChild(ic))
  }
  if (target.tagName === 'A' && newHref !== undefined) {
    target.setAttribute('href', newHref)
  }
  return doc.body.innerHTML
}

export function applyImageUpdate(html: string, imgIndex: number, newSrc: string, newAlt?: string): string {
  if (typeof DOMParser === 'undefined' || !html) return html
  const parser = new DOMParser()
  const doc = parser.parseFromString(html, 'text/html')
  const imgs = Array.from(doc.body.querySelectorAll<HTMLImageElement>('img'))
  const target = imgs[imgIndex]
  if (!target) return html
  target.setAttribute('src', newSrc)
  if (newAlt !== undefined) target.setAttribute('alt', newAlt)
  return doc.body.innerHTML
}
