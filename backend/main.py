Apply
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AI Business Analyst API", version="0.1.0")


class ReviewRequest(BaseModel):
    text: str
    model: str = "qwen"


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/analyze")
def analyze(req: ReviewRequest) -> dict:
    return {
        "sentiment": "neutral",
        "topics": [],
        "summary": "LLM будет подключена на следующем этапе",
        "model": req.model,
    }
