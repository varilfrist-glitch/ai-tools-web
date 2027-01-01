import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="AI Tools Backend")

# Website (Netlify/Vercel) irraa akka waamamuuf CORS bani
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ScriptReq(BaseModel):
    prompt: str

@app.get("/")
def health():
    return {"status": "ok"}

@app.post("/api/script")
def make_script(req: ScriptReq):
    api_key = os.environ.get("LLM_API_KEY")
    text = req.prompt.strip() or "Viidiyoo gabaabaa"
    return {
        "script": f"Mata-duree: {text}\n\n1. Seensa: Baga nagaan dhuftan!\n2. Qabxii ijoo: {text} irratti yaada gabaabaa.\n3. Xumura: Subscribe gochuu hin dagatinaa.",
        "api_key_configured": bool(api_key),
    }
