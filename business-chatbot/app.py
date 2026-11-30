"""One-process POC web API. No public upload endpoint or shared chat history."""
import logging
import threading
import time
from collections import deque
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, Field

ROOT = Path(__file__).resolve().parent
log = logging.getLogger(__name__)


class Question(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    question: str = Field(min_length=1, max_length=1000)


def create_app(engine_factory=None):
    @asynccontextmanager
    async def lifespan(app):
        if engine_factory is None:
            from rag import BusinessRAG
            app.state.engine = BusinessRAG(ROOT / "business.pdf")
        else:
            app.state.engine = engine_factory()
        app.state.lock = threading.Lock()
        app.state.requests = deque()
        yield

    app = FastAPI(lifespan=lifespan, docs_url=None, redoc_url=None)

    @app.get("/")
    def home():
        return FileResponse(ROOT / "static" / "index.html")

    @app.get("/healthz")
    def health():
        return {"status": "ready", "pages_without_text": app.state.engine.blank_pages}

    @app.get("/guide.pdf")
    def guide():
        return FileResponse(ROOT / "business.pdf", media_type="application/pdf")

    @app.post("/api/chat")
    def chat(payload: Question):
        if not app.state.lock.acquire(blocking=False):
            raise HTTPException(429, "The demo is busy. Please try again shortly.")
        try:
            now = time.monotonic()
            recent = app.state.requests
            while recent and recent[0] <= now - 60:
                recent.popleft()
            if len(recent) >= 12:
                raise HTTPException(429, "The demo has reached its request limit. Please wait a minute.")
            recent.append(now)
            return app.state.engine.answer(payload.question)
        except HTTPException:
            raise
        except Exception:
            log.exception("Answer generation failed")
            raise HTTPException(503, "The model could not answer. Please try again later.") from None
        finally:
            app.state.lock.release()

    return app


app = create_app()
