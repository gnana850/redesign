import sqlite3

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from backend import generate_redesign_with_tool
from db import get_chat_messages, get_chat_session, get_chat_sessions, init_db


app = FastAPI(title="PROJECT REIMAGINE API")


class RedesignRequest(BaseModel):
    room_description: str = Field(min_length=1, max_length=2000)
    theme: str = Field(min_length=1, max_length=100)
    budget_min: float = Field(ge=0)
    budget_max: float = Field(ge=0)
    room_type: str | None = Field(default=None, max_length=100)
    photo_name: str | None = Field(default=None, max_length=255)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/redesign")
def redesign(request: RedesignRequest):
    if request.budget_max < request.budget_min:
        raise HTTPException(
            status_code=400,
            detail="budget_max must be greater than or equal to budget_min",
        )

    question = (
        f"Create a {request.theme} redesign for {request.room_description}. "
        f"Room type: {request.room_type or 'not specified'}. "
        f"Budget range: {request.budget_min:g}-{request.budget_max:g}."
    )

    try:
        result = generate_redesign_with_tool(question)
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Gemini is unavailable. Please try again later.",
        )

    if result.get("fallback"):
        raise HTTPException(
            status_code=503,
            detail="Gemini is unavailable or the AI tool could not run.",
        )

    return {
        "answer": result["answer"],
        "tool_used": result["tool_used"],
        "tool_output": result["tool_output"],
        "sources": result.get("sources", []),
    }


@app.get("/sessions")
def sessions():
    try:
        init_db()
        return {"sessions": get_chat_sessions()}
    except sqlite3.Error:
        raise HTTPException(
            status_code=503,
            detail="The chat database is unavailable.",
        )


@app.get("/sessions/{session_id}/messages")
def session_messages(session_id: int):
    try:
        init_db()
        session = get_chat_session(session_id)
        if session is None:
            raise HTTPException(status_code=404, detail="Session not found")

        return {
        "session": session,
            "messages": get_chat_messages(session_id),
        }
    except sqlite3.Error:
        raise HTTPException(
            status_code=503,
            detail="The chat database is unavailable.",
        )
