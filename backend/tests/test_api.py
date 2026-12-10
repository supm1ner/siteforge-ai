from pathlib import Path
import pytest
from fastapi.testclient import TestClient

from app import config, database
from app.main import app


@pytest.fixture(autouse=True)
def temp_db(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    db_file = tmp_path / "test_siteforge.db"
    monkeypatch.setattr(config.settings, "db_path", str(db_file))
    monkeypatch.setattr(config.settings, "ai_provider", "demo")
    monkeypatch.setattr(config.settings, "yookassa_shop_id", "")
    monkeypatch.setattr(config.settings, "yookassa_secret_key", "")
    database.init_db()
    yield


def test_full_saas_flow():
    with TestClient(app) as client:
        # 1. Register user
        reg = client.post(
            "/api/auth/register",
            json={"email": "founder@example.ru", "name": "Алексей", "password": "secret123"},
        )
        assert reg.status_code == 200
        token = reg.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        assert reg.json()["user"]["plan"] == "free"
        assert reg.json()["user"]["max_sites"] == 2

        # 2. Templates, block presets & Vue Bits library available
        tpls = client.get("/api/templates")
        assert tpls.status_code == 200
        assert len(tpls.json()["templates"]) >= 8
        assert len(tpls.json()["block_presets"]) >= 10

        lib = client.get("/api/library")
        assert lib.status_code == 200
        assert lib.json()["registry"]["vue_bits_total"] >= 200

        # 3. Premium template blocked on free plan
        pro_create = client.post(
            "/api/sites",
            headers=headers,
            json={"title": "Мой курс", "template_id": "online-course"},
        )
        assert pro_create.status_code == 403

        # 4. AI site generation works & increments counter
        ai_resp = client.post(
            "/api/ai/generate-site",
            headers=headers,
            json={"prompt": "Кофейня с авторским кофе и свежими круассанами в центре"},
        )
        assert ai_resp.status_code == 200
        assert ai_resp.json()["provider"] == "demo"
        assert ai_resp.json()["ai_generations_used"] == 1
        generated = ai_resp.json()["generated"]

        # 4b. Short prompt & wizard parameters (colors + Vue Bits effects)
        short_ai = client.post(
            "/api/ai/generate-site",
            headers=headers,
            json={
                "prompt": "AI",
                "niche": "SaaS / IT",
                "brand_name": "Pulse",
                "colors": {"primaryColor": "#ff4d2e", "bgColor": "#0b0b0c"},
                "effects": {"heroEffect": "liquid-circles", "cardEffect": "shader"},
                "sections": ["stats", "features", "pricing"],
            },
        )
        assert short_ai.status_code == 200
        assert short_ai.json()["generated"]["theme"]["primaryColor"] == "#ff4d2e"
        assert short_ai.json()["generated"]["theme"]["heroEffect"] == "liquid-circles"
        assert short_ai.json()["generated"]["theme"]["cardEffect"] == "shader"

        # 5. Create 2 sites on free plan, 3rd blocked
        s1 = client.post(
            "/api/sites",
            headers=headers,
            json={
                "title": "Кофейня Утро",
                "theme": generated["theme"],
                "blocks": generated["blocks"],
            },
        )
        assert s1.status_code == 200
        site_id = s1.json()["site"]["id"]
        slug = s1.json()["site"]["slug"]

        s2 = client.post(
            "/api/sites",
            headers=headers,
            json={"title": "Студия", "template_id": "agency-studio"},
        )
        assert s2.status_code == 200

        s3 = client.post(
            "/api/sites",
            headers=headers,
            json={"title": "Лишний сайт", "template_id": "saas-ai"},
        )
        assert s3.status_code == 403

        # 6. Publish & public view shows watermark on free plan
        pub = client.post(f"/api/sites/{site_id}/publish", headers=headers)
        assert pub.status_code == 200
        assert pub.json()["site"]["is_published"] is True

        public_view = client.get(f"/api/public/sites/{slug}")
        assert public_view.status_code == 200
        assert public_view.json()["show_watermark"] is True

        # 7. YooKassa Demo SBP Checkout -> Upgrade to Pro
        chk = client.post(
            "/api/billing/checkout",
            headers=headers,
            json={"plan": "pro", "payment_method": "sbp"},
        )
        assert chk.status_code == 200
        assert chk.json()["mode"] == "demo"
        payment_id = chk.json()["payment"]["id"]

        conf = client.post(f"/api/billing/demo-confirm/{payment_id}", headers=headers)
        assert conf.status_code == 200
        assert conf.json()["user"]["plan"] == "pro"
        assert conf.json()["user"]["max_sites"] == 10

        # 8. Now watermark is removed and pro template works
        public_view_pro = client.get(f"/api/public/sites/{slug}")
        assert public_view_pro.status_code == 200
        assert public_view_pro.json()["show_watermark"] is False

        pro_site = client.post(
            "/api/sites",
            headers=headers,
            json={"title": "Онлайн-школа", "template_id": "online-course"},
        )
        assert pro_site.status_code == 200
