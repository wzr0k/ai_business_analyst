Apply
import json
import os

from openai import OpenAI

QWEN_BASE = "https://dashscope.aliyuncs.com/compatible-mode/v1"
DEEPSEEK_BASE = "https://api.deepseek.com/v1"

PROMPT_TEMPLATE = (
    "Проанализируй отзыв и верни JSON строго по схеме: "
    '{"sentiment": "positive|neutral|negative", '
    '"topics": ["..."], "summary": "..."}. '
    "Отзыв: {text}"
)


def analyze_review(text: str, model: str = "qwen") -> dict:
    if model == "qwen":
        client = OpenAI(api_key=os.getenv("QWEN_API_KEY"), base_url=QWEN_BASE)
        model_name = "qwen-plus"
    elif model == "deepseek":
        client = OpenAI(api_key=os.getenv("DEEPSEEK_API_KEY"), base_url=DEEPSEEK_BASE)
        model_name = "deepseek-chat"
    else:
        raise ValueError(f"Unknown model: {model}")

    response = client.chat.completions.create(
        model=model_name,
        messages=[{"role": "user", "content": PROMPT_TEMPLATE.format(text=text)}],
        temperature=0.1,
        response_format={"type": "json_object"},
    )
    return json.loads(response.choices[0].message.content)
