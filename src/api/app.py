import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI
from pydantic import BaseModel
from agent.charity_agent import CharityAgent
from utils.config import Config
import datetime

app = FastAPI(title="Charity Helper AI Agent", version="1.0.0")

class RequestModel(BaseModel):
    request_text: str
    contact: str = None

agent = CharityAgent()

@app.get("/")
async def root():
    return {"message": "Charity Helper AI Agent API"}

@app.post("/api/process")
async def process_request(request: RequestModel):
    result = agent.process_request(request.request_text)
    return {
        "id": f"req_{int(datetime.datetime.now().timestamp())}",
        "category": result.get("category", "Unknown"),
        "urgency_level": result.get("urgency_level", "Medium"),
        "sentiment": result.get("sentiment", "Neutral"),
        "confidence": 0.8,
        "recommended_resources": result.get("recommended_resources", []),
        "suggested_actions": result.get("suggested_actions", []),
        "processed_at": datetime.datetime.now().isoformat()
    }

@app.get("/api/categories")
async def get_categories():
    return {"categories": Config.CATEGORIES}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)