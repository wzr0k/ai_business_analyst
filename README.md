# AI Business Analyst

Веб-сервис интеллектуальной аналитики отзывов и доходов для малого и среднего
бизнеса на базе LLM Qwen и DeepSeek.

**Направление:** Искусственный интеллект
**Научный руководитель:** Сергей Горбунов
**Команда:** Артемчук Даниил Михайлович, Олесько Владимир Иванович

## Стек

- Python 3.11
- FastAPI — backend API
- Streamlit — дашборд
- pandas — ETL
- Qwen API, DeepSeek API — LLM-анализ
- SQLite — хранение (MVP)
- Docker, GitHub Actions — CI и воспроизводимость

## Запуск

```bash
pip install -r requirements.txt
cp .env.example .env
uvicorn backend.main:app --reload
streamlit run frontend/app.py
```

## Структура

- `backend/` — API и клиент LLM
- `frontend/` — Streamlit-дашборд
- `data/` — пример данных
- `docs/` — материалы проекта
