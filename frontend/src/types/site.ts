export interface UserProfile {
  id: number
  email: string
  name: string
  plan: 'free' | 'pro' | 'business'
  plan_name: string
  plan_expires_at: string | null
  ai_generations_used: number
  ai_generations_limit: number
  ai_reset_at: string
  sites_count: number
  max_sites: number | null
  max_blocks_per_site: number | null
  allow_premium_templates: boolean
  remove_watermark: boolean
  allow_html_export: boolean
}

export interface PlanConfig {
  id: 'free' | 'pro' | 'business'
  name: string
  price_rub: number
  max_sites: number | null
  max_blocks_per_site: number | null
  ai_generations_per_month: number
  allow_premium_templates: boolean
  remove_watermark: boolean
  allow_html_export: boolean
  description: string
  features: string[]
}

export interface SiteTheme {
  primaryColor: string
  bgColor: string
  surfaceColor: string
  textColor: string
  mutedColor: string
  borderColor?: string
  fontFamily: string
  fontDisplay?: string
  fontMono?: string
  borderRadius: string
  heroEffect?: 'none' | 'aurora' | 'particles' | 'aurora-particles' | 'liquid-circles'
  textEffect?: 'none' | 'blur'
  cardEffect?: 'none' | 'spotlight' | 'shader'
  microControls?: 'classic' | 'rubber'
  buttonEffect?: 'classic' | 'specular'
  heroLayout?: 'centered' | 'split' | 'editorial'
  featuresLayout?: 'cards' | 'bento' | 'list'
  designStyle?: 'glass-dark' | 'editorial-light' | 'brutalist-grid'
}

export interface SiteBlock {
  id: string
  type: string
  data: Record<string, any>
}

export interface SiteItem {
  id: number
  user_id: number
  title: string
  slug: string
  template_id: string | null
  theme: SiteTheme
  blocks: SiteBlock[]
  is_published: boolean
  published_at: string | null
  created_at: string
  updated_at: string
}

export interface TemplateItem {
  id: string
  name: string
  category: string
  tier: 'free' | 'pro'
  description: string
  theme: SiteTheme
  blocks: SiteBlock[]
}

export interface BlockPreset {
  type: string
  label: string
  description: string
  category: string
  default_data: Record<string, any>
}

export interface PaymentRecord {
  id: number
  provider: string
  external_id: string
  plan: string
  amount_rub: number
  status: 'pending' | 'succeeded' | 'canceled'
  payment_method: string
  confirmation_url: string | null
  created_at: string
  paid_at: string | null
}
