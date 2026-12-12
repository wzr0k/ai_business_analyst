import json
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(ENV_PATH, override=True)

QWEN_BASE = "https://dashscope.aliyuncs.com/compatible-mode/v1"
DEEPSEEK_BASE = "https://api.deepseek.com/v1"

PROMPT_TEMPLATE = (
    "Проанализируй отзыв и верни JSON строго по схеме: "
    '{{"sentiment": "positive|neutral|negative", '
    '"topics": ["..."], "summary": "..."}}. '
    "Отзыв: {text}"
)


def _get_api_key(model: str) -> str:
    load_dotenv(ENV_PATH, override=True)
    if model == "qwen":
        key = os.getenv("QWEN_API_KEY")
        if not key:
            raise RuntimeError("Не задан QWEN_API_KEY в .env")
        return key
    if model == "deepseek":
        key = os.getenv("DEEPSEEK_API_KEY")
        if not key:
            raise RuntimeError("Не задан DEEPSEEK_API_KEY в .env")
        return key
    raise ValueError(f"Unknown model: {model}")


def analyze_review(text: str, model: str = "qwen") -> dict:
    api_key = _get_api_key(model)

    if model == "qwen":
        client = OpenAI(api_key=api_key, base_url=QWEN_BASE)
        model_name = "qwen-plus"
    else:
        client = OpenAI(api_key=api_key, base_url=DEEPSEEK_BASE)
        model_name = "deepseek-chat"

    response = client.chat.completions.create(
        model=model_name,
        messages=[{"role": "user", "content": PROMPT_TEMPLATE.format(text=text)}],
        temperature=0.1,
        response_format={"type": "json_object"},
    )
    return json.loads(response.choices[0].message.content)
