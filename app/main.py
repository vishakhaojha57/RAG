"""FastAPI application: the chat page, a health check and the chat endpoint."""

from pathlib import Path
from typing import Annotated

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, StringConstraints

INDEX_HTML = Path(__file__).resolve().parent.parent / "web" / "index.html"
PLACEHOLDER_REPLY = "Thanks for your message! I'm a placeholder and can't answer questions yet."

app = FastAPI(title="Store Support Chatbot")


class ChatRequest(BaseModel):
    message: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)]


class ChatResponse(BaseModel):
    reply: str


@app.get("/", include_in_schema=False)
def index() -> FileResponse:
    return FileResponse(INDEX_HTML)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/chat")
def chat(request: ChatRequest) -> ChatResponse:
    # TODO: replace the placeholder with a call to app.llm.generate_reply.
    return ChatResponse(reply=PLACEHOLDER_REPLY)
