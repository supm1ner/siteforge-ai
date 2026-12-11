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

        # 9. Blank site keeps Header + Hero + Contact/Footer structure
        blank = client.post("/api/sites", headers=headers, json={"title": "Пустой проект"})
        assert blank.status_code == 200
        assert len(blank.json()["site"]["blocks"]) == 3


def test_html_validator_sanitizes_mobile_overflow_and_broken_images():
    from app.html_validator import sanitize_section_html

    raw = (
        '<section class="w-[520px]">'
        '<div class="grid grid-cols-3 gap-4">'
        '<img src="https://placehold.co/600x400" alt="">'
        '<img src="" alt="Заглушка">'
        "</div></section>"
    )
    cleaned = sanitize_section_html(raw, prompt="Кофейня и пекарня", niche="coffee")
    assert "w-[520px]" not in cleaned or "max-w-[520px]" in cleaned
    assert "w-full max-w-[520px]" in cleaned
    assert "grid-cols-1" in cleaned
    assert "placehold.co" not in cleaned
    assert "images.unsplash.com/" in cleaned
    assert 'alt=""' not in cleaned


def test_multi_niche_generation_rewrite_and_html_export():
    import re

    prompts = [
        ("Кофейня и ремесленная пекарня «Покровка 19» в центре Москвы", None),
        ("Итальянский ресторан «Solyanka Bistro» с пастой и винной картой", None),
        ("Школа паркура и фрирана «URBAN JUMP» для взрослых и подростков", None),
        ("Мужской барбершоп «NORTH CUT» со стрижкой и оформлением бороды", None),
        ("Студия йоги и пилатеса «PRANA» в Санкт-Петербурге с утренними классами", None),
        ("Студия авто-детейлинга «GARAGE 77»: полировка, керамика 9H и плёнка", None),
        ("Онлайн-школа продуктового дизайна с живыми разборами и менторами", None),
        ("Локальный бренд минималистичной одежды из хлопка и льна «MONO»", None),
        ("Архитектурное бюро и проектирование загородных домов «ФОРМА»", None),
        ("Стоматологическая клиника бережного лечения и имплантации «DENT»", None),
        ("Салон красоты и аппаратного ухода за кожей «LUMIÈRE»", None),
        ("B2B SaaS-платформа сквозной аналитики и коллтрекинга для стартапов", "SaaS / IT"),
    ]

    with TestClient(app) as client:
        reg = client.post(
            "/api/auth/register",
            json={"email": "qa@example.ru", "name": "Тестер", "password": "secret123"},
        )
        assert reg.status_code == 200
        headers = {"Authorization": f"Bearer {reg.json()['access_token']}"}

        # Upgrade to business so we get 200 AI quota & HTML export enabled
        chk = client.post(
            "/api/billing/checkout",
            headers=headers,
            json={"plan": "business", "payment_method": "sbp"},
        )
        assert chk.status_code == 200
        conf = client.post(f"/api/billing/demo-confirm/{chk.json()['payment']['id']}", headers=headers)
        assert conf.status_code == 200
        assert conf.json()["user"]["allow_html_export"] is True

        seen_bg: set[str] = set()
        seen_primary: set[str] = set()
        seen_signatures: set[str] = set()
        sample_generated = None

        for prompt, niche in prompts:
            resp = client.post(
                "/api/ai/generate-site",
                headers=headers,
                json={"prompt": prompt, "niche": niche},
            )
            assert resp.status_code == 200, prompt
            gen = resp.json()["generated"]
            if sample_generated is None:
                sample_generated = gen
            blocks = gen["blocks"]
            assert len(blocks) >= 4, prompt

            theme = gen["theme"]
            seen_bg.add(theme["bgColor"].lower())
            seen_primary.add(theme["primaryColor"].lower())

            joined_html = ""
            for blk in blocks:
                assert blk["type"] == "section"
                blk_html = blk["data"]["html"]
                joined_html += blk_html
                # Check responsive mobile safety
                assert not re.search(r"(?<!max-)w-\[(?:[4-9]\d\d|\d{4})px\]", blk_html), f"Fixed width overflow in {prompt}"
                assert "placehold.co" not in blk_html and "via.placeholder" not in blk_html
                for gm in re.finditer(r'class=["\'][^"\']*\bgrid-cols-(3|4|5)\b[^"\']*["\']', blk_html):
                    assert "grid-cols-1" in gm.group(0) or "grid-cols-2" in gm.group(0), f"Uncollapsed grid in {prompt}"

            h1_m = re.search(r"<h1[^>]*>(.*?)</h1>", joined_html, re.S)
            assert h1_m is not None, f"Missing <h1> in {prompt}"
            seen_signatures.add(re.sub(r"\s+", " ", h1_m.group(1)).strip())

        assert len(seen_bg) >= 5
        assert len(seen_primary) >= 6
        assert len(seen_signatures) >= 10

        # Rewrite an HTML section block via AI
        target_blk = sample_generated["blocks"][1]
        rw = client.post(
            "/api/ai/rewrite-block",
            headers=headers,
            json={
                "block_type": target_blk["type"],
                "instruction": "Сделай акцент на утренней доставке и добавь тёплый тон",
                "current_data": target_blk["data"],
            },
        )
        assert rw.status_code == 200
        assert isinstance(rw.json()["data"].get("html"), str)

        # Save site and verify exported HTML (SEO meta, Vue Bits classes, viewport)
        created = client.post(
            "/api/sites",
            headers=headers,
            json={
                "title": sample_generated["title"],
                "theme": sample_generated["theme"],
                "blocks": sample_generated["blocks"],
            },
        )
        assert created.status_code == 200
        site_id = created.json()["site"]["id"]
        exp = client.get(f"/api/sites/{site_id}/export-html", headers=headers)
        assert exp.status_code == 200
        exported_html = exp.json()["html"]
        assert '<meta name="viewport"' in exported_html
        assert '<meta name="description"' in exported_html
        assert '<meta property="og:title"' in exported_html
        assert "sf-specular-on" in exported_html or "sf-shader-on" in exported_html
        assert "placehold.co" not in exported_html

        # Verify all TEMPLATES can be instantiated cleanly on business plan
        tpls = client.get("/api/templates").json()["templates"]
        assert any(t["id"] == "restaurant-bistro" for t in tpls)
        assert any(t["id"] == "yoga-studio" for t in tpls)
        assert any(t["id"] == "auto-detailing" for t in tpls)
        for t in tpls:
            assert len(t["blocks"]) >= 3
