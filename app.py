from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from database import Base, engine
from routers.interaction import router as interaction_router
from agent import agent
from models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI-First CRM HCP Module",
    description="Healthcare Professional Interaction Management API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(interaction_router)

@app.get("/")
def home():
    return {"message": "Welcome to AI-First CRM HCP Backend", "status": "Running Successfully"}

@app.get("/health")
def health():
    return {"status": "Healthy"}

class ChatRequest(BaseModel):
    message: str

# @app.post("/agent/chat")
# def chat(request: ChatRequest):
#     result = agent.invoke({"messages": [{"role": "user", "content": request.message}]})
#     # If tool returned structured JSON, pass it through directly
#     if isinstance(result, dict) and (
#         "hcp_name" in result or "summary" in result or "follow_up" in result or "interactions" in result
#     ):
#         return {"response": result}
#     # Otherwise, fallback to last message
#     return {"response": result["messages"][-1].content}
@app.post("/agent/chat")
def chat(request: ChatRequest):
    try:
        result = agent.invoke({"messages": [{"role": "user", "content": request.message}]})
        if isinstance(result, dict) and (
            "hcp_name" in result or "summary" in result or "follow_up" in result or "interactions" in result
        ):
            return {"response": result}
        return {"response": result["messages"][-1].content}
    except Exception as e:
        # Return a safe JSON error instead of 500
        return {"error": str(e)}
