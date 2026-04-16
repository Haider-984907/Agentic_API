from pydantic import BaseModel,Field

class ChatRequest(BaseModel):
    message: str = Field(default="nothing else")

class ChatResponse(BaseModel):
    reply: str