from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from pydantic import BaseModel
from datetime import datetime
import api_analysis

app = FastAPI(title="🛡️ SentinelAI Backend", version="1.0.0")

# Register the real analysis router
app.include_router(api_analysis.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class HealthCheck(BaseModel):
    status: str
    timestamp: str
    offline_mode: bool

@app.get("/", response_model=HealthCheck)
async def root():
    return {
        "status": "active",
        "timestamp": datetime.now().isoformat(),
        "offline_mode": True
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
