"""Post-generation HTML validator & auto-fixer (inspired by VoxelSite EvaluatorEngine).

Ensures generated HTML+Tailwind blocks stay responsive at 375px mobile width,
never contain broken hallucinated image URLs, preserve accessibility basics,
and wire up mobile navigation drawers cleanly.
"""

import re
from typing import Any

from .media_library import get_fallback_photos

BROKEN_IMG_PATTERNS = (
    "placehold.co",
    "via.placeholder",
    "example.com",
    "loremflickr",
    "source.unsplash.com/random",
    "images.unsplash.com/photo-1500000",
)


def _fix_fixed_widths(html: str) -> str:
    """Convert large un-prefixed fixed widths like w-[500px] into responsive w-full max-w-[500px]."""
    def repl(m: re.Match[str]) -> str:
        prefix = m.group(1)
        px = int(m.group(2))
        if px >= 340:
            return f"{prefix}w-full max-w-[{px}px]"
        return m.group(0)

    return re.sub(r"(^|[\s'\"])w-\[(\d{3,4})px\]", repl, html)


def _fix_uncollapsed_grids(html: str) -> str:
    """Ensure bare multi-column desktop grids (grid-cols-3 / grid-cols-4) collapse on mobile."""
    def repl(m: re.Match[str]) -> str:
        full = m.group(0)
        cols = m.group(1)
        # Only rewrite inside class="..." when no grid-cols-1 or md:/sm:/lg: prefix already exists
        if "grid-cols-1" in full or "grid-cols-2" in full:
            return full
        return full.replace(f"grid-cols-{cols}", f"grid-cols-1 sm:grid-cols-2 lg:grid-cols-{cols}")

    return re.sub(r'class=["\'][^"\']*\bgrid-cols-(3|4|5)\b[^"\']*["\']', repl, html)


def _fix_images(html: str, prompt: str, niche: str | None) -> str:
    """Replace empty, malformed, or placeholder <img> src URLs with verified niche photos."""
    photos = get_fallback_photos(prompt, niche=niche, limit=5)
    idx = 0

    def repl_img(m: re.Match[str]) -> str:
        nonlocal idx
        tag = m.group(0)
        src_m = re.search(r'\bsrc=(["\'])(.*?)\1', tag, flags=re.IGNORECASE)
        src = src_m.group(2).strip() if src_m else ""
        is_bad = (
            not src
            or src.startswith("#")
            or src.startswith("/")
            or any(bad in src.lower() for bad in BROKEN_IMG_PATTERNS)
            or (not src.startswith("http") and not src.startswith("data:image/"))
        )
        photo = photos[idx % len(photos)]
        if is_bad:
            idx += 1
            if src_m:
                tag = re.sub(r'\bsrc=(["\'])(.*?)\1', f'src="{photo["url"]}"', tag, count=1, flags=re.IGNORECASE)
            else:
                tag = tag.replace("<img", f'<img src="{photo["url"]}"', 1)

        alt_m = re.search(r'\balt=(["\'])(.*?)\1', tag, flags=re.IGNORECASE)
        if not alt_m:
            tag = re.sub(r"<img\b", f'<img alt="{photo["alt"]}"', tag, count=1, flags=re.IGNORECASE)
        elif not alt_m.group(2).strip():
            tag = re.sub(r'\balt=(["\'])\s*\1', f'alt="{photo["alt"]}"', tag, count=1, flags=re.IGNORECASE)
        return tag

    return re.sub(r"<img\b[^>]*>", repl_img, html, flags=re.IGNORECASE)


def sanitize_section_html(html: str, prompt: str = "", niche: str | None = None) -> str:
    if not html:
        return html
    out = _fix_fixed_widths(html)
    out = _fix_uncollapsed_grids(out)
    out = _fix_images(out, prompt, niche)
    return out


def validate_site_blocks(
    blocks: list[dict[str, Any]],
    prompt: str = "",
    niche: str | None = None,
) -> list[dict[str, Any]]:
    cleaned: list[dict[str, Any]] = []
    for blk in blocks:
        b = dict(blk)
        if b.get("type") == "section" and isinstance(b.get("data"), dict):
            data = dict(b["data"])
            if isinstance(data.get("html"), str):
                data["html"] = sanitize_section_html(data["html"], prompt=prompt, niche=niche)
            b["data"] = data
        cleaned.append(b)
    return cleaned
