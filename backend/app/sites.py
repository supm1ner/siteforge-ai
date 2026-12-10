import copy
import html
import json
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from fastapi import APIRouter, Depends, HTTPException

from .ai_service import generate_site_with_ai, rewrite_block_with_ai
from .auth import get_current_user
from .database import db_session
from .plans import get_plan
from .schemas import (
    AiGenerateSiteRequest,
    AiRewriteBlockRequest,
    CreateSiteRequest,
    SiteTheme,
    UpdateSiteRequest,
)
from .templates_data import BLOCK_PRESETS, TEMPLATES, get_template_by_id

router = APIRouter(prefix="/api", tags=["sites"])


def _slugify(text: str) -> str:
    translit = {
        "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e",
        "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
        "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
        "ф": "f", "х": "h", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "sch",
        "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya",
    }
    res = "".join(translit.get(ch, ch) for ch in text.lower())
    res = re.sub(r"[^a-z0-9]+", "-", res).strip("-")
    return res or "site"


def _unique_slug(conn: Any, base: str, exclude_id: int | None = None) -> str:
    slug = _slugify(base)[:50]
    candidate = slug
    idx = 1
    while True:
        row = conn.execute("SELECT id FROM sites WHERE slug = ?", (candidate,)).fetchone()
        if not row or (exclude_id is not None and row["id"] == exclude_id):
            return candidate
        idx += 1
        candidate = f"{slug}-{idx}"


def _serialize_site(row: Any) -> dict[str, Any]:
    d = dict(row)
    return {
        "id": d["id"],
        "user_id": d["user_id"],
        "title": d["title"],
        "slug": d["slug"],
        "template_id": d["template_id"],
        "theme": json.loads(d["theme_json"]),
        "blocks": json.loads(d["blocks_json"]),
        "is_published": bool(d["is_published"]),
        "published_at": d["published_at"],
        "created_at": d["created_at"],
        "updated_at": d["updated_at"],
    }


@router.get("/templates")
def get_templates_and_blocks() -> dict[str, Any]:
    return {"templates": TEMPLATES, "block_presets": BLOCK_PRESETS}


@router.get("/library")
def get_component_library() -> dict[str, Any]:
    reg_path = Path(__file__).resolve().parents[2] / "library" / "registry.json"
    registry: dict[str, Any] = {}
    if reg_path.exists():
        registry = json.loads(reg_path.read_text(encoding="utf-8"))
    return {
        "registry": registry,
        "templates_count": len(TEMPLATES),
        "block_presets_count": len(BLOCK_PRESETS),
    }


@router.get("/sites")
def list_sites(user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    with db_session() as conn:
        rows = conn.execute(
            "SELECT * FROM sites WHERE user_id = ? ORDER BY updated_at DESC",
            (user["id"],),
        ).fetchall()
    return {"sites": [_serialize_site(r) for r in rows]}


@router.post("/sites")
async def create_site(
    body: CreateSiteRequest,
    user: dict[str, Any] = Depends(get_current_user),
) -> dict[str, Any]:
    if user["max_sites"] is not None and user["sites_count"] >= user["max_sites"]:
        raise HTTPException(
            status_code=403,
            detail=f"Достигнут лимит сайтов ({user['max_sites']}) для тарифа {user['plan_name']}. Обновите подписку!",
        )

    theme = (body.theme or SiteTheme()).model_dump()
    blocks: list[dict[str, Any]] = []
    template_id = body.template_id

    if template_id:
        tpl = get_template_by_id(template_id)
        if not tpl:
            raise HTTPException(status_code=404, detail="Шаблон не найден")
        if tpl["tier"] == "pro" and not user["allow_premium_templates"]:
            raise HTTPException(
                status_code=403,
                detail="Этот премиум-шаблон доступен на тарифах Про и Бизнес.",
            )
        theme = copy.deepcopy(tpl["theme"])
        blocks = copy.deepcopy(tpl["blocks"])
    elif body.prompt:
        if user["ai_generations_used"] >= user["ai_generations_limit"]:
            raise HTTPException(
                status_code=403,
                detail="Исчерпан месячный лимит ИИ-генераций. Перейдите на тариф Про или Бизнес.",
            )
        ai_data, _ = await generate_site_with_ai(body.prompt)
        theme = ai_data.get("theme", theme)
        blocks = ai_data.get("blocks", [])
        with db_session() as conn:
            conn.execute(
                "UPDATE users SET ai_generations_used = ai_generations_used + 1 WHERE id = ?",
                (user["id"],),
            )
    elif body.blocks:
        blocks = [b.model_dump() for b in body.blocks]
    else:
        default_tpl = TEMPLATES[0]
        theme = copy.deepcopy(default_tpl["theme"])
        blocks = copy.deepcopy(default_tpl["blocks"][:3])

    if user["max_blocks_per_site"] is not None and len(blocks) > user["max_blocks_per_site"]:
        blocks = blocks[: user["max_blocks_per_site"]]

    now_iso = datetime.now(timezone.utc).isoformat()
    with db_session() as conn:
        slug = _unique_slug(conn, f"{body.title}-{uuid.uuid4().hex[:4]}")
        cur = conn.execute(
            """
            INSERT INTO sites (user_id, title, slug, template_id, theme_json, blocks_json, is_published, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, 0, ?, ?)
            """,
            (
                user["id"],
                body.title.strip(),
                slug,
                template_id,
                json.dumps(theme, ensure_ascii=False),
                json.dumps(blocks, ensure_ascii=False),
                now_iso,
                now_iso,
            ),
        )
        row = conn.execute("SELECT * FROM sites WHERE id = ?", (cur.lastrowid,)).fetchone()
    return {"site": _serialize_site(row)}


@router.get("/sites/{site_id}")
def get_site(site_id: int, user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    with db_session() as conn:
        row = conn.execute(
            "SELECT * FROM sites WHERE id = ? AND user_id = ?",
            (site_id, user["id"]),
        ).fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="Сайт не найден")
    return {"site": _serialize_site(row)}


@router.put("/sites/{site_id}")
def update_site(
    site_id: int,
    body: UpdateSiteRequest,
    user: dict[str, Any] = Depends(get_current_user),
) -> dict[str, Any]:
    with db_session() as conn:
        row = conn.execute(
            "SELECT * FROM sites WHERE id = ? AND user_id = ?",
            (site_id, user["id"]),
        ).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Сайт не найден")

        title = body.title.strip() if body.title else row["title"]
        slug = row["slug"]
        if body.slug:
            slug = _unique_slug(conn, body.slug, exclude_id=site_id)

        theme_json = json.dumps(body.theme.model_dump(), ensure_ascii=False) if body.theme else row["theme_json"]

        if body.blocks is not None:
            if user["max_blocks_per_site"] is not None and len(body.blocks) > user["max_blocks_per_site"]:
                raise HTTPException(
                    status_code=403,
                    detail=f"На тарифе {user['plan_name']} доступно до {user['max_blocks_per_site']} блоков на странице.",
                )
            blocks_json = json.dumps([b.model_dump() for b in body.blocks], ensure_ascii=False)
        else:
            blocks_json = row["blocks_json"]

        now_iso = datetime.now(timezone.utc).isoformat()
        conn.execute(
            """
            UPDATE sites
            SET title = ?, slug = ?, theme_json = ?, blocks_json = ?, updated_at = ?
            WHERE id = ?
            """,
            (title, slug, theme_json, blocks_json, now_iso, site_id),
        )
        updated = conn.execute("SELECT * FROM sites WHERE id = ?", (site_id,)).fetchone()
    return {"site": _serialize_site(updated)}


@router.delete("/sites/{site_id}")
def delete_site(site_id: int, user: dict[str, Any] = Depends(get_current_user)) -> dict[str, bool]:
    with db_session() as conn:
        cur = conn.execute(
            "DELETE FROM sites WHERE id = ? AND user_id = ?",
            (site_id, user["id"]),
        )
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Сайт не найден")
    return {"deleted": True}


@router.post("/sites/{site_id}/publish")
def publish_site(site_id: int, user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    now_iso = datetime.now(timezone.utc).isoformat()
    with db_session() as conn:
        cur = conn.execute(
            "UPDATE sites SET is_published = 1, published_at = ?, updated_at = ? WHERE id = ? AND user_id = ?",
            (now_iso, now_iso, site_id, user["id"]),
        )
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Сайт не найден")
        row = conn.execute("SELECT * FROM sites WHERE id = ?", (site_id,)).fetchone()
    return {"site": _serialize_site(row)}


@router.post("/sites/{site_id}/unpublish")
def unpublish_site(site_id: int, user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    now_iso = datetime.now(timezone.utc).isoformat()
    with db_session() as conn:
        cur = conn.execute(
            "UPDATE sites SET is_published = 0, updated_at = ? WHERE id = ? AND user_id = ?",
            (now_iso, site_id, user["id"]),
        )
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Сайт не найден")
        row = conn.execute("SELECT * FROM sites WHERE id = ?", (site_id,)).fetchone()
    return {"site": _serialize_site(row)}


@router.get("/sites/{site_id}/export-html")
def export_site_html(site_id: int, user: dict[str, Any] = Depends(get_current_user)) -> dict[str, str]:
    if not user["allow_html_export"]:
        raise HTTPException(status_code=403, detail="Экспорт HTML доступен только на тарифе Бизнес.")
    with db_session() as conn:
        row = conn.execute("SELECT * FROM sites WHERE id = ? AND user_id = ?", (site_id, user["id"])).fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="Сайт не найден")
    site = _serialize_site(row)
    theme = site["theme"]
    sections = []
    for blk in site["blocks"]:
        d = blk["data"]
        title = html.escape(str(d.get("title") or d.get("brand") or ""))
        sub = html.escape(str(d.get("subtitle") or d.get("copyright") or ""))
        sections.append(f"<section style='padding:48px 24px;max-width:1080px;margin:0 auto;'><h2>{title}</h2><p>{sub}</p></section>")
    doc = (
        f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><title>{html.escape(site['title'])}</title></head>"
        f"<body style='margin:0;background:{theme['bgColor']};color:{theme['textColor']};font-family:{theme['fontFamily']};'>"
        f"{''.join(sections)}</body></html>"
    )
    return {"html": doc, "filename": f"{site['slug']}.html"}


@router.get("/public/sites/{slug}")
def get_public_site(slug: str) -> dict[str, Any]:
    with db_session() as conn:
        row = conn.execute("SELECT * FROM sites WHERE slug = ? AND is_published = 1", (slug,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Опубликованный сайт не найден")
        owner = conn.execute("SELECT plan FROM users WHERE id = ?", (row["user_id"],)).fetchone()
    plan_cfg = get_plan(owner["plan"] if owner else "free")
    return {
        "site": _serialize_site(row),
        "show_watermark": not plan_cfg.remove_watermark,
    }


@router.post("/ai/generate-site")
async def ai_generate_site(
    body: AiGenerateSiteRequest,
    user: dict[str, Any] = Depends(get_current_user),
) -> dict[str, Any]:
    if user["ai_generations_used"] >= user["ai_generations_limit"]:
        raise HTTPException(
            status_code=403,
            detail="Лимит ИИ-генераций на этот месяц исчерпан. Обновите подписку!",
        )

    result, used_provider = await generate_site_with_ai(
        body.prompt,
        niche=body.niche,
        style=body.style,
        brand_name=body.brand_name,
        colors=body.colors,
        effects=body.effects,
        sections=body.sections,
    )
    if user["max_blocks_per_site"] is not None:
        result["blocks"] = result.get("blocks", [])[: user["max_blocks_per_site"]]

    with db_session() as conn:
        conn.execute(
            "UPDATE users SET ai_generations_used = ai_generations_used + 1 WHERE id = ?",
            (user["id"],),
        )
        updated_used = conn.execute(
            "SELECT ai_generations_used FROM users WHERE id = ?", (user["id"],)
        ).fetchone()["ai_generations_used"]

    return {
        "generated": result,
        "provider": used_provider,
        "ai_generations_used": updated_used,
        "ai_generations_limit": user["ai_generations_limit"],
    }


@router.post("/ai/rewrite-block")
async def ai_rewrite_block(
    body: AiRewriteBlockRequest,
    user: dict[str, Any] = Depends(get_current_user),
) -> dict[str, Any]:
    if user["ai_generations_used"] >= user["ai_generations_limit"]:
        raise HTTPException(
            status_code=403,
            detail="Лимит ИИ-генераций на этот месяц исчерпан. Обновите подписку!",
        )

    new_data, used_provider = await rewrite_block_with_ai(
        body.block_type, body.instruction, body.current_data
    )
    with db_session() as conn:
        conn.execute(
            "UPDATE users SET ai_generations_used = ai_generations_used + 1 WHERE id = ?",
            (user["id"],),
        )
    return {"data": new_data, "provider": used_provider}
