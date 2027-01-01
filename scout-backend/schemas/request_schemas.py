from pydantic import BaseModel


class ChatRequest(BaseModel):
    text: str


class PageRequest(BaseModel):
    title: str
    url: str
    text: str


class AgentRequest(BaseModel):
    title: str
    url: str
    text: str
    user_goal: str
