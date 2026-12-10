import pandas as pd
import streamlit as st

from backend.llm_client import analyze_review

st.set_page_config(page_title="AI Business Analyst", layout="wide")
st.title("ИИ-аналитик отзывов и доходов")
st.caption("Qwen + DeepSeek · MVP")

uploaded = st.file_uploader("Загрузите CSV с отзывами (колонка review)", type=["csv"])
model = st.selectbox("Модель", ["qwen", "deepseek"])

if uploaded:
    df = pd.read_csv(uploaded)
    df.columns = [c.strip().lower() for c in df.columns]
    st.dataframe(df.head())

    if st.button("Проанализировать первые 10 отзывов"):
        results = []
        for text in df["review"].astype(str).head(10):
            try:
                results.append(analyze_review(text, model=model))
            except Exception as exc:
                results.append({"sentiment": "error", "topics": [], "summary": str(exc)})

        st.json(results)
        sentiments = [r["sentiment"] for r in results]
        st.bar_chart(pd.Series(sentiments).value_counts())
