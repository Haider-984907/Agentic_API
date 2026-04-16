from fastapi import FastAPI
from scheme import ChatRequest, ChatResponse
from agent_setup import run_agent

app =FastAPI(
    title="hello agent api",
    description="",
    version="0.1.0"
)  

# 1stEndpoint or 1st api

@app.get("/")
def read_root():
    return {"status": "running"}

# 2ndEndpoint or 2nd api
@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        response = await run_agent(request.message)
        return ChatResponse(reply=response)
    except Exception:
        pass