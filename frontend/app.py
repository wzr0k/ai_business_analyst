import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pandas as pd
import streamlit as st

from backend.llm_client import analyze_review

st.set_page_config(page_title="AI Business Analyst", layout="wide")
st.title("ИИ-аналитик отзывов и доходов")
st.caption("Qwen + DeepSeek · MVP")

default_csv = ROOT / "data" / "sample_reviews.csv"

uploaded = st.file_uploader(
    "Загрузите CSV с отзывами (колонка review) — или используйте sample_reviews.csv",
    type=["csv"],
)
model = st.selectbox("Модель", ["deepseek", "qwen"], index=0)
if model == "qwen":
    st.warning("Для модели qwen нужен QWEN_API_KEY в .env. Сейчас доступен deepseek.")

if uploaded is not None:
    df = pd.read_csv(uploaded)
elif default_csv.exists():
    df = pd.read_csv(default_csv)
    st.info(f"Загружен файл по умолчанию: {default_csv.name}")
else:
    st.warning("Загрузите CSV-файл с колонкой review")
    st.stop()

df.columns = [c.strip().lower() for c in df.columns]
st.dataframe(df.head())

if "review" not in df.columns:
    st.error("В CSV нет колонки 'review'. Колонки: " + ", ".join(df.columns))
    st.stop()

if st.button("Проанализировать первые 10 отзывов"):
    results = []
    progress = st.progress(0.0, text="Анализирую отзывы...")
    texts = df["review"].astype(str).head(10).tolist()

    for i, text in enumerate(texts, start=1):
        try:
            results.append(analyze_review(text, model=model))
        except Exception as exc:
            results.append({"sentiment": "error", "topics": [], "summary": str(exc)})
        progress.progress(i / len(texts), text=f"Обработано {i}/{len(texts)}")

    progress.empty()
    st.json(results)

    sentiments = pd.Series([r.get("sentiment", "error") for r in results])
    st.bar_chart(sentiments.value_counts())