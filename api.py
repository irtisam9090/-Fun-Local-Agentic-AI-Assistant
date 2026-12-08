"""Optional FastAPI demo.  Run:  uvicorn api:app --reload   (docs at /docs)"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.agent import TrendPilotAgent

app = FastAPI(title="TrendPilot API")
agent = TrendPilotAgent(verbose=False)


class GenerateRequest(BaseModel):
    topic: str
    platform: str = "LinkedIn"
    tone: str = "professional and exciting"
    output_type: str = "post and reel script"


@app.post("/generate-content")
def generate_content(req: GenerateRequest):
    try:
        r = agent.run(req.topic, req.platform, req.tone, req.output_type)
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))
    return {
        "hook": r["hook"],
        "caption": r["caption"],
        "hashtags": r["hashtags"],
        "reel_script": r["reel_script"],
        "saved_file": r["saved_file"],
    }
