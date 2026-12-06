from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
import edge_tts

app = FastAPI(title="Roblox AI Voice Studio")

class VoiceRequest(BaseModel):
    text: str = Field(min_length=1)
    character: str
    emotion: str

# Indonesian neural voices. Character presets shape delivery with pitch/rate;
# they do not clone a specific Roblox user's voice.
PRESETS = {
    "noob_pria": ("id-ID-ArdiNeural", "+18Hz", "+18%"),
    "pro_pria": ("id-ID-ArdiNeural", "+2Hz", "+5%"),
    "kakak_pria": ("id-ID-ArdiNeural", "-2Hz", "-5%"),
    "villain_pria": ("id-ID-ArdiNeural", "-18Hz", "-12%"),
    "noob_wanita": ("id-ID-GadisNeural", "+20Hz", "+16%"),
    "cute_wanita": ("id-ID-GadisNeural", "+15Hz", "+8%"),
    "gamer_wanita": ("id-ID-GadisNeural", "+5Hz", "+12%"),
    "calm_wanita": ("id-ID-GadisNeural", "-5Hz", "-12%"),
}
EMOTIONS = {
    "ceria": ("+12%", "+5Hz"),
    "sedih": ("-18%", "-8Hz"),
    "marah": ("+8%", "+10Hz"),
    "takut": ("+20%", "+12Hz"),
    "semangat": ("+22%", "+8Hz"),
    "santai": ("-8%", "-3Hz"),
    "puitis": ("-12%", "+0Hz"),
    "dramatis": ("-5%", "-5Hz"),
}

@app.post("/api/tts")
async def text_to_speech(req: VoiceRequest):
    if not req.text.strip():
        raise HTTPException(400, "Narasi tidak boleh kosong.")
    if req.character not in PRESETS or req.emotion not in EMOTIONS:
        raise HTTPException(400, "Pilihan suara atau emosi tidak valid.")

    voice, base_pitch, base_rate = PRESETS[req.character]
    emotion_rate, emotion_pitch = EMOTIONS[req.emotion]

    # Keep the preset character recognizable while applying the selected vibe.
    rate = emotion_rate if req.emotion != "santai" else "-8%"
    pitch = base_pitch
    if req.emotion in ("sedih", "marah", "takut", "puitis", "dramatis"):
        pitch = emotion_pitch

    try:
        communicate = edge_tts.Communicate(
            text=req.text,
            voice=voice,
            rate=rate,
            pitch=pitch,
            volume="+0%"
        )
        audio = bytearray()
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio.extend(chunk["data"])
        if not audio:
            raise RuntimeError("Mesin suara tidak menghasilkan audio.")
        return Response(
            content=bytes(audio),
            media_type="audio/mpeg",
            headers={"Content-Disposition": 'attachment; filename="roblox-voice.mp3"'}
        )
    except Exception as exc:
        raise HTTPException(502, f"Gagal membuat audio: {str(exc)}")

app.mount("/", StaticFiles(directory="static", html=True), name="static")
