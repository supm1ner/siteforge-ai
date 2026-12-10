import hashlib
import hmac
import secrets
from datetime import datetime, timedelta, timezone
from typing import Any

import jwt
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from .config import settings
from .database import db_session
from .plans import PLANS, get_plan
from .schemas import LoginRequest, RegisterRequest

router = APIRouter(prefix="/api/auth", tags=["auth"])
security = HTTPBearer(auto_error=False)


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def iso_now() -> str:
    return utc_now().isoformat()


def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 120_000)
    return f"{salt}${dk.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt, expected_hex = stored_hash.split("$", 1)
    except ValueError:
        return False
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 120_000)
    return hmac.compare_digest(dk.hex(), expected_hex)


def create_access_token(user_id: int, email: str) -> str:
    expire = utc_now() + timedelta(minutes=settings.access_token_expire_minutes)
    payload = {"sub": str(user_id), "email": email, "exp": expire}
    return jwt.encode(payload, settings.jwt_secret, algorithm="HS256")


def sync_user_limits(conn: Any, user_row: Any) -> dict[str, Any]:
    user = dict(user_row)
    now = utc_now()
    changed = False

    if user["plan"] != "free" and user["plan_expires_at"]:
        expires = datetime.fromisoformat(user["plan_expires_at"])
        if expires <= now:
            user["plan"] = "free"
            user["plan_expires_at"] = None
            changed = True

    reset_at = datetime.fromisoformat(user["ai_reset_at"])
    if reset_at <= now:
        user["ai_generations_used"] = 0
        user["ai_reset_at"] = (now + timedelta(days=30)).isoformat()
        changed = True

    if changed:
        conn.execute(
            """
            UPDATE users
            SET plan = ?, plan_expires_at = ?, ai_generations_used = ?, ai_reset_at = ?
            WHERE id = ?
            """,
            (
                user["plan"],
                user["plan_expires_at"],
                user["ai_generations_used"],
                user["ai_reset_at"],
                user["id"],
            ),
        )

    sites_count = conn.execute(
        "SELECT COUNT(*) AS cnt FROM sites WHERE user_id = ?", (user["id"],)
    ).fetchone()["cnt"]

    plan_cfg = get_plan(user["plan"])
    return {
        "id": user["id"],
        "email": user["email"],
        "name": user["name"],
        "plan": user["plan"],
        "plan_name": plan_cfg.name,
        "plan_expires_at": user["plan_expires_at"],
        "ai_generations_used": user["ai_generations_used"],
        "ai_generations_limit": plan_cfg.ai_generations_per_month,
        "ai_reset_at": user["ai_reset_at"],
        "sites_count": sites_count,
        "max_sites": plan_cfg.max_sites,
        "max_blocks_per_site": plan_cfg.max_blocks_per_site,
        "allow_premium_templates": plan_cfg.allow_premium_templates,
        "remove_watermark": plan_cfg.remove_watermark,
        "allow_html_export": plan_cfg.allow_html_export,
    }


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(security),
) -> dict[str, Any]:
    if not credentials or credentials.scheme.lower() != "bearer":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Требуется авторизация")
    try:
        payload = jwt.decode(credentials.credentials, settings.jwt_secret, algorithms=["HS256"])
        user_id = int(payload["sub"])
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Недействительный токен")

    with db_session() as conn:
        row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Пользователь не найден")
        return sync_user_limits(conn, row)


@router.post("/register")
def register(body: RegisterRequest) -> dict[str, Any]:
    email = body.email.strip().lower()
    now = utc_now()
    reset_at = (now + timedelta(days=30)).isoformat()
    pw_hash = hash_password(body.password)

    with db_session() as conn:
        existing = conn.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
        if existing:
            raise HTTPException(status_code=409, detail="Пользователь с таким email уже существует")

        cur = conn.execute(
            """
            INSERT INTO users (email, name, password_hash, plan, ai_generations_used, ai_reset_at, created_at)
            VALUES (?, ?, ?, 'free', 0, ?, ?)
            """,
            (email, body.name.strip(), pw_hash, reset_at, now.isoformat()),
        )
        user_id = cur.lastrowid
        row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
        user_data = sync_user_limits(conn, row)

    token = create_access_token(user_data["id"], email)
    return {"access_token": token, "token_type": "bearer", "user": user_data}


@router.post("/login")
def login(body: LoginRequest) -> dict[str, Any]:
    email = body.email.strip().lower()
    with db_session() as conn:
        row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        if not row or not verify_password(body.password, row["password_hash"]):
            raise HTTPException(status_code=401, detail="Неверный email или пароль")
        user_data = sync_user_limits(conn, row)

    token = create_access_token(user_data["id"], email)
    return {"access_token": token, "token_type": "bearer", "user": user_data}


@router.get("/me")
def me(user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    return {"user": user, "plans": [vars(p) for p in PLANS.values()]}
