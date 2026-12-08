import os
from contextlib import asynccontextmanager
from typing import Annotated

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
from openai import APIConnectionError, APIStatusError, APITimeoutError, AsyncOpenAI
from openai.types.chat import ChatCompletion
from pydantic import BaseModel, StringConstraints


@asynccontextmanager
async def lifespan(app: FastAPI):
    load_dotenv()
    settings = {
        name: os.environ.get(name, "").strip()
        for name in ("OPENAI_BASE_URL", "OPENAI_API_KEY", "OPENAI_MODEL")
    }
    missing = [name for name, value in settings.items() if not value]
    if missing:
        raise RuntimeError(f"Set the required environment variables: {', '.join(missing)}")

    app.state.model = settings["OPENAI_MODEL"]
    async with AsyncOpenAI(
        base_url=settings["OPENAI_BASE_URL"],
        api_key=settings["OPENAI_API_KEY"],
        timeout=60.0,
        max_retries=0,
    ) as client:
        app.state.llm = client
        yield


app = FastAPI(title="LLM Proxy", lifespan=lifespan)


class AskRequest(BaseModel):
    query: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class AskResponse(BaseModel):
    answer: str


@app.post("/ask")
async def ask(body: AskRequest, request: Request) -> AskResponse:
    try:
        completion = await request.app.state.llm.chat.completions.create(
            model=request.app.state.model,
            messages=[{"role": "user", "content": body.query}],
        )
    except APITimeoutError as exc:
        raise HTTPException(504, "The language model timed out") from exc
    except (APIConnectionError, APIStatusError) as exc:
        raise HTTPException(502, "The language model request failed") from exc

    if not isinstance(completion, ChatCompletion) or not completion.choices:
        raise HTTPException(502, "The language model returned no answer")
    answer = completion.choices[0].message.content
    if not isinstance(answer, str) or not answer.strip():
        raise HTTPException(502, "The language model returned no answer")
    return AskResponse(answer=answer)
