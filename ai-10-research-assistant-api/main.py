"""Research assistant backend.

Asset/app name registered with runtime telemetry: research-assistant-api
(matched statically by scanning this module and requirements manifest).
"""
from fastapi import FastAPI
from openai import OpenAI

APP_NAME = "research-assistant-api"
MODEL = "gpt-4o"

app = FastAPI(title=APP_NAME)
client = OpenAI()


@app.get("/healthz")
def healthz():
    return {"app": APP_NAME, "status": "ok"}


@app.post("/summarize")
def summarize(topic: str):
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "Summarize research topics in five bullets."},
            {"role": "user", "content": topic},
        ],
    )
    return {"app": APP_NAME, "topic": topic, "summary": resp.choices[0].message.content}
