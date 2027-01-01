hereimport os
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="AI Tools Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ScriptReq(BaseModel):
    prompt: str


class TtsReq(BaseModel):
    text: str
    voice: str = "default"


@app.get("/")
def health():
    return {"status": "ok"}


@app.post("/api/script")
def make_script(req: ScriptReq):
    api_key = os.environ.get("LLM_API_KEY")
    topic = req.prompt.strip() or "Viidiyoo gabaabaa"
    return {
        "script": (
            f"Mata-duree: {topic}\n\n"
            f"1. Seensa: Baga nagaan dhuftan!\n"
            f"2. Qabxii ijoo: {topic} irratti yaada gabaabaa.\n"
            f"3. Xumura: Subscribe gochuu hin dagatinaa."
        ),
        "api_key_configured": bool(api_key),
    }


@app.post("/api/tts")
def make_tts(req: TtsReq):
    text = req.text.strip() or "Baga nagaan dhuftan!"
    return {
        "status": "stub",
        "voice": req.voice,
        "message": "TTS provider API backend irratti hidhamuu qaba.",
        "preview_text": text[:120],
    }


@app.post("/api/captions")
async def make_captions(file: UploadFile = File(...)):
    content = await file.read()
    return {
        "filename": file.filename,
        "bytes_received": len(content),
        "srt_sample": "1\n00:00:00,000 --> 00:00:03,000\nSubtitles API backend irratti hidhamuu qaba.\n",
    }


@app.post("/api/bg-remove")
async def remove_bg(file: UploadFile = File(...)):
    content = await file.read()
    return {
        "filename": file.filename,
        "bytes_received": len(content),
        "status": "stub",
        "message": "Background removal API/FFmpeg backend irratti hidhamuu qaba.",
    }
