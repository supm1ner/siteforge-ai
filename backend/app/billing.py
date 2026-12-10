import uuid
from datetime import datetime, timedelta, timezone
from typing import Any

import httpx
from fastapi import APIRouter, Depends, HTTPException, Request

from .auth import get_current_user, sync_user_limits
from .config import settings
from .database import db_session
from .plans import PLANS, get_plan
from .schemas import CreateCheckoutRequest

router = APIRouter(prefix="/api/billing", tags=["billing"])


def _activate_plan(conn: Any, user_id: int, plan_id: str) -> dict[str, Any]:
    now = datetime.now(timezone.utc)
    expires_at = (now + timedelta(days=30)).isoformat()
    reset_at = (now + timedelta(days=30)).isoformat()
    conn.execute(
        """
        UPDATE users
        SET plan = ?, plan_expires_at = ?, ai_generations_used = 0, ai_reset_at = ?
        WHERE id = ?
        """,
        (plan_id, expires_at, reset_at, user_id),
    )
    row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    return sync_user_limits(conn, row)


@router.get("/plans")
def list_plans() -> dict[str, Any]:
    return {
        "plans": [
            {
                "id": p.id,
                "name": p.name,
                "price_rub": p.price_rub,
                "max_sites": p.max_sites,
                "max_blocks_per_site": p.max_blocks_per_site,
                "ai_generations_per_month": p.ai_generations_per_month,
                "allow_premium_templates": p.allow_premium_templates,
                "remove_watermark": p.remove_watermark,
                "allow_html_export": p.allow_html_export,
                "description": p.description,
                "features": list(p.features),
            }
            for p in PLANS.values()
        ],
        "yookassa_configured": bool(settings.yookassa_shop_id and settings.yookassa_secret_key),
    }


@router.get("/payments")
def list_payments(user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    with db_session() as conn:
        rows = conn.execute(
            "SELECT * FROM payments WHERE user_id = ? ORDER BY id DESC LIMIT 20",
            (user["id"],),
        ).fetchall()
    return {"payments": [dict(r) for r in rows]}


@router.post("/checkout")
async def create_checkout(
    body: CreateCheckoutRequest,
    user: dict[str, Any] = Depends(get_current_user),
) -> dict[str, Any]:
    plan_cfg = get_plan(body.plan)
    if plan_cfg.price_rub <= 0:
        raise HTTPException(status_code=400, detail="Бесплатный тариф не требует оплаты")

    now_iso = datetime.now(timezone.utc).isoformat()
    idempotence_key = str(uuid.uuid4())

    if settings.yookassa_shop_id and settings.yookassa_secret_key:
        payload = {
            "amount": {"value": f"{plan_cfg.price_rub:.2f}", "currency": "RUB"},
            "capture": True,
            "payment_method_data": {"type": body.payment_method},
            "confirmation": {
                "type": "redirect",
                "return_url": f"{settings.app_base_url}/billing?status=success",
            },
            "description": f"Подписка SiteForge AI — {plan_cfg.name} (1 мес.)",
            "metadata": {"user_id": str(user["id"]), "plan": plan_cfg.id},
        }
        async with httpx.AsyncClient(timeout=15.0) as client:
            resp = await client.post(
                "https://api.yookassa.ru/v3/payments",
                json=payload,
                auth=(settings.yookassa_shop_id, settings.yookassa_secret_key),
                headers={"Idempotence-Key": idempotence_key},
            )
        if resp.status_code >= 400:
            raise HTTPException(status_code=502, detail=f"Ошибка ЮKassa: {resp.text}")
        data = resp.json()
        external_id = data["id"]
        confirmation_url = data.get("confirmation", {}).get("confirmation_url")
        provider = "yookassa"
    else:
        external_id = f"demo_yk_{uuid.uuid4().hex[:12]}"
        confirmation_url = None
        provider = "demo"

    with db_session() as conn:
        cur = conn.execute(
            """
            INSERT INTO payments (user_id, provider, external_id, plan, amount_rub, status, payment_method, confirmation_url, created_at)
            VALUES (?, ?, ?, ?, ?, 'pending', ?, ?, ?)
            """,
            (
                user["id"],
                provider,
                external_id,
                plan_cfg.id,
                plan_cfg.price_rub,
                body.payment_method,
                confirmation_url,
                now_iso,
            ),
        )
        payment_id = cur.lastrowid
        payment = dict(conn.execute("SELECT * FROM payments WHERE id = ?", (payment_id,)).fetchone())

    return {
        "payment": payment,
        "mode": provider,
        "sbp_qr_payload": f"https://qr.nspk.ru/demo/{external_id}?sum={plan_cfg.price_rub * 100}&cur=RUB"
        if body.payment_method == "sbp"
        else None,
    }


@router.post("/demo-confirm/{payment_id}")
def demo_confirm_payment(
    payment_id: int,
    user: dict[str, Any] = Depends(get_current_user),
) -> dict[str, Any]:
    with db_session() as conn:
        payment = conn.execute(
            "SELECT * FROM payments WHERE id = ? AND user_id = ?",
            (payment_id, user["id"]),
        ).fetchone()
        if not payment:
            raise HTTPException(status_code=404, detail="Платёж не найден")
        if payment["provider"] != "demo":
            raise HTTPException(status_code=400, detail="Только демо-платежи подтверждаются вручную")
        if payment["status"] == "succeeded":
            row = conn.execute("SELECT * FROM users WHERE id = ?", (user["id"],)).fetchone()
            return {"payment": dict(payment), "user": sync_user_limits(conn, row)}

        now_iso = datetime.now(timezone.utc).isoformat()
        conn.execute(
            "UPDATE payments SET status = 'succeeded', paid_at = ? WHERE id = ?",
            (now_iso, payment_id),
        )
        updated_user = _activate_plan(conn, user["id"], payment["plan"])
        updated_payment = dict(conn.execute("SELECT * FROM payments WHERE id = ?", (payment_id,)).fetchone())

    return {"payment": updated_payment, "user": updated_user}


@router.post("/yookassa-webhook")
async def yookassa_webhook(request: Request) -> dict[str, str]:
    body = await request.json()
    event = body.get("event")
    obj = body.get("object", {})
    external_id = obj.get("id")
    if not external_id:
        return {"status": "ignored"}

    with db_session() as conn:
        payment = conn.execute(
            "SELECT * FROM payments WHERE external_id = ?", (external_id,)
        ).fetchone()
        if not payment:
            return {"status": "not_found"}

        if event == "payment.succeeded" and payment["status"] != "succeeded":
            now_iso = datetime.now(timezone.utc).isoformat()
            conn.execute(
                "UPDATE payments SET status = 'succeeded', paid_at = ? WHERE id = ?",
                (now_iso, payment["id"]),
            )
            _activate_plan(conn, payment["user_id"], payment["plan"])
        elif event == "payment.canceled":
            conn.execute(
                "UPDATE payments SET status = 'canceled' WHERE id = ?",
                (payment["id"],),
            )

    return {"status": "ok"}


@router.post("/cancel")
def cancel_subscription(user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    with db_session() as conn:
        conn.execute(
            "UPDATE users SET plan = 'free', plan_expires_at = NULL WHERE id = ?",
            (user["id"],),
        )
        row = conn.execute("SELECT * FROM users WHERE id = ?", (user["id"],)).fetchone()
        updated_user = sync_user_limits(conn, row)
    return {"user": updated_user}
