from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
import edge_tts
import asyncio

app = FastAPI(title="BloxVoice TTS Studio")

# Character presets control delivery style; they do not clone a real person's voice.
CHARACTERS = {
    "male": {"voice": "id-ID-ArdiNeural", "rate": "+0%", "pitch": "+0Hz"},
    "female": {"voice": "id-ID-GadisNeural", "rate": "+0%", "pitch": "+0Hz"},
    "boy": {"voice": "id-ID-ArdiNeural", "rate": "+8%", "pitch": "+18Hz"},
    "girl": {"voice": "id-ID-GadisNeural", "rate": "+8%", "pitch": "+12Hz"},
    "villain": {"voice": "id-ID-ArdiNeural", "rate": "-8%", "pitch": "-12Hz"},
    "robot": {"voice": "id-ID-ArdiNeural", "rate": "-5%", "pitch": "+5Hz"},
    "narrator": {"voice": "id-ID-GadisNeural", "rate": "-5%", "pitch": "-2Hz"},
    "funny": {"voice": "id-ID-ArdiNeural", "rate": "+15%", "pitch": "+14Hz"},
}

EMOTIONS = {
    "normal": {"rate": "+0%", "pitch": "+0Hz"},
    "happy": {"rate": "+10%", "pitch": "+12Hz"},
    "sad": {"rate": "-12%", "pitch": "-8Hz"},
    "angry": {"rate": "+8%", "pitch": "-10Hz"},
    "scared": {"rate": "+18%", "pitch": "+15Hz"},
    "whisper": {"rate": "-18%", "pitch": "-4Hz"},
    "excited": {"rate": "+20%", "pitch": "+18Hz"},
    "calm": {"rate": "-10%", "pitch": "-2Hz"},
}

class VoiceRequest(BaseModel):
    text: str = Field(min_length=1, max_length=3000)
    character: str = "male"
    emotion: str = "normal"

@app.get("/", response_class=HTMLResponse)
async def home():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/health")
async def health():
    return {"status": "ok", "service": "BloxVoice TTS Studio"}

@app.post("/api/tts")
async def generate_voice(payload: VoiceRequest):
    text = payload.text.strip()
    if not text:
        raise HTTPException(status_code=400, detail="Teks tidak boleh kosong.")

    character = CHARACTERS.get(payload.character)
    emotion = EMOTIONS.get(payload.emotion)
    if character is None:
        raise HTTPException(status_code=400, detail="Pilihan karakter tidak valid.")
    if emotion is None:
        raise HTTPException(status_code=400, detail="Pilihan emosi tidak valid.")

    # Combine character and emotion settings, keeping the final values in safe bounds.
    rate = emotion["rate"] if emotion["rate"] != "+0%" else character["rate"]
    pitch = emotion["pitch"] if emotion["pitch"] != "+0Hz" else character["pitch"]

    try:
        communicator = edge_tts.Communicate(
            text=text,
            voice=character["voice"],
            rate=rate,
            pitch=pitch,
        )
        audio_parts = []
        async for chunk in communicator.stream():
            if chunk["type"] == "audio":
                audio_parts.append(chunk["data"])
        audio_data = b"".join(audio_parts)
        if not audio_data:
            raise RuntimeError("Layanan suara tidak mengembalikan audio.")
        return Response(
            content=audio_data,
            media_type="audio/mpeg",
            headers={"Content-Disposition": 'attachment; filename="BloxVoice.mp3"'},
        )
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail="Gagal membuat suara. Coba lagi beberapa saat."
        ) from exc

app.mount("/static", StaticFiles(directory="static"), name="static")
