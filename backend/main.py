from fastapi import FastAPI
from pydantic import BaseModel

from backend.llm_client import analyze_review

app = FastAPI(title="AI Business Analyst API", version="0.1.0")


class ReviewRequest(BaseModel):
    text: str
    model: str = "qwen"


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/analyze")
def analyze(req: ReviewRequest) -> dict:
    return analyze_review(req.text, model=req.model)
