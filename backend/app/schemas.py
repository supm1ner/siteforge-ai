from typing import Any
from pydantic import BaseModel, Field


class RegisterRequest(BaseModel):
    email: str = Field(..., min_length=3, max_length=120)
    name: str = Field(..., min_length=1, max_length=80)
    password: str = Field(..., min_length=6, max_length=128)


class LoginRequest(BaseModel):
    email: str
    password: str


class SiteTheme(BaseModel):
    primaryColor: str = "#6366f1"
    bgColor: str = "#0f172a"
    surfaceColor: str = "#1e293b"
    textColor: str = "#f8fafc"
    mutedColor: str = "#94a3b8"
    borderColor: str = "rgba(255,255,255,0.12)"
    fontFamily: str = "Inter, system-ui, sans-serif"
    fontDisplay: str = "Inter"
    fontMono: str = "JetBrains Mono"
    borderRadius: str = "16px"
    heroEffect: str = "aurora"  # none | aurora | particles | aurora-particles | liquid-circles
    textEffect: str = "blur"    # none | blur
    cardEffect: str = "spotlight"  # none | spotlight | shader
    microControls: str = "rubber"  # classic | rubber
    buttonEffect: str = "specular"  # classic | specular
    heroLayout: str = "centered"  # centered | split | editorial
    featuresLayout: str = "cards"  # cards | bento | list
    designStyle: str = "glass-dark"  # glass-dark | editorial-light | brutalist-grid


class SiteBlock(BaseModel):
    id: str
    type: str
    data: dict[str, Any]


class CreateSiteRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=120)
    template_id: str | None = None
    prompt: str | None = None
    theme: SiteTheme | None = None
    blocks: list[SiteBlock] | None = None


class UpdateSiteRequest(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=120)
    slug: str | None = Field(default=None, min_length=2, max_length=80)
    theme: SiteTheme | None = None
    blocks: list[SiteBlock] | None = None


class AiGenerateSiteRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=2000)
    niche: str | None = None
    style: str | None = None
    brand_name: str | None = None
    colors: dict[str, str] | None = None
    effects: dict[str, str] | None = None
    sections: list[str] | None = None
    model: str | None = None


class AiRewriteBlockRequest(BaseModel):
    block_type: str
    instruction: str = Field(..., min_length=1, max_length=500)
    current_data: dict[str, Any]
    model: str | None = None


class CreateCheckoutRequest(BaseModel):
    plan: str = Field(..., pattern="^(pro|business)$")
    payment_method: str = Field(default="sbp", pattern="^(sbp|bank_card)$")
