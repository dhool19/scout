from fastapi import APIRouter

from schemas.request_schemas import ChatRequest, PageRequest, AgentRequest
from services.openai_service import ask_openai
from prompts.page_prompts import webpage_summary_prompt

router = APIRouter()


@router.post("/chat")
def chat(data: ChatRequest):
    response = ask_openai(
        system_prompt="You are Scout, a helpful AI assistant.",
        user_prompt=data.text
    )

    return {"response": response}


@router.post("/summarize-page")
def summarize_page(data: PageRequest):
    prompt = webpage_summary_prompt(
        title=data.title,
        url=data.url,
        text=data.text
    )

    summary = ask_openai(
        system_prompt="You summarize webpages clearly and helpfully.",
        user_prompt=prompt
    )

    return {"summary": summary}


@router.post("/key-points")
def key_points(data: PageRequest):
    prompt = f"""
You are Scout, an AI browser research assistant.

Extract the most important key points from this webpage.

Title: {data.title}
URL: {data.url}

Text:
{data.text[:12000]}
"""

    result = ask_openai(
        system_prompt="You extract clean, useful key points from webpages.",
        user_prompt=prompt
    )

    return {"key_points": result}


@router.post("/flashcards")
def flashcards(data: PageRequest):
    prompt = f"""
You are Scout, an AI study assistant.

Create 5 useful flashcards from this webpage.

Format:
Q: ...
A: ...

Title: {data.title}
URL: {data.url}

Text:
{data.text[:12000]}
"""

    result = ask_openai(
        system_prompt="You create helpful study flashcards.",
        user_prompt=prompt
    )

    return {"flashcards": result}


@router.post("/agent")
def agent(data: AgentRequest):
    user_goal = data.user_goal.lower()

    if "flashcard" in user_goal or "quiz" in user_goal:
        task = "flashcards"

    elif (
        "key point" in user_goal
        or "main point" in user_goal
        or "important" in user_goal
        or "bullet" in user_goal
    ):
        task = "key_points"

    elif "summary" in user_goal or "summarize" in user_goal:
        task = "summary"

    elif "explain" in user_goal or "simple" in user_goal or "easy" in user_goal:
        task = "explain"

    elif "project" in user_goal or "idea" in user_goal:
        task = "project_ideas"

    elif "note" in user_goal or "study" in user_goal:
        task = "study_notes"

    else:
        task = "general"

    prompt = f"""
You are Scout, an agentic AI browser assistant.

The user asked:
{data.user_goal}

Detected task:
{task}

Current webpage:

Title: {data.title}
URL: {data.url}

Page text:
{data.text[:12000]}

Your job:
- Understand the user's goal
- Use the detected task to choose the best response format
- Complete the task clearly and helpfully
"""

    result = ask_openai(
        system_prompt="You are Scout, an agentic browser assistant that chooses the best task based on user intent.",
        user_prompt=prompt
    )

    return {
        "task": task,
        "result": result
    }