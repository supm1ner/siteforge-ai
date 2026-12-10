# SiteForge AI — Конструктор сайтов с ИИ и подпиской

Аналог Wix и Tilda с ИИ-помощником (подбор ниши, палитры, эффектов и блоков), визуальным блочным редактором, библиотекой компонентов **Vue Bits** (`library/vue-bits` — 218 компонентов), скиллом адаптивного дизайна (`backend/app/skills/site_design_skill.md`), лимитами по тарифам и ежемесячной подпиской через ЮKassa / СБП.

## Стек
- **Frontend:** Vue 3, TypeScript, Vite, Tailwind CSS, Vue Router
- **Backend:** Python, FastAPI, SQLite, PyJWT, httpx

## Запуск локально

### 1. Backend (Python / FastAPI)
```bash
cd backend
cp .env.example .env
.venv/bin/uvicorn app.main:app --reload --port 8000
```

### 2. Frontend (Vue 3 / Vite)
```bash
cd frontend
npm run dev
```

Откройте `http://localhost:5173`.

## Переменные окружения (`backend/.env`)
- `AI_PROVIDER=auto` (`auto` | `gemini` | `openai` | `demo`) — если API-ключи не заданы, работает умный локальный демо-генератор.
- `GEMINI_API_KEY` / `OPENAI_API_KEY` — ключи для реальной ИИ-генерации.
- `YOOKASSA_SHOP_ID` / `YOOKASSA_SECRET_KEY` — если не заданы, включается локальный демо-режим оплаты ЮKassa / СБП.
