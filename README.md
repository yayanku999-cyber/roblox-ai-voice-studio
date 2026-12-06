# BloxVoice TTS Studio

Aplikasi text-to-speech bahasa Indonesia berbasis FastAPI + Edge TTS.

## Struktur
- `app.py` — backend API `/api/tts`
- `static/index.html` — antarmuka web, pemutar audio, dan tombol download MP3
- `requirements.txt` — dependensi Python
- `render.yaml` — konfigurasi deploy Render Blueprint

## Jalankan lokal
```bash
pip install -r requirements.txt
uvicorn app:app --reload
```
Buka `http://127.0.0.1:8000`.

## Deploy Render
1. Upload/commit seluruh isi folder proyek ke root repository GitHub.
2. Di Render, pilih **New > Blueprint** dan hubungkan repository.
3. Render membaca `render.yaml`; lanjutkan deploy jika layanan tersedia untuk akun Anda.
4. Setelah deploy, buka URL `.onrender.com` dan uji `/health`.

Catatan: Render dapat meminta verifikasi akun sesuai kebijakan mereka. Jangan memasukkan data kartu jika Anda tidak nyaman. Paket gratis dan ketersediaannya dapat berubah mengikuti kebijakan Render.

## Catatan suara
Edge TTS membutuhkan koneksi internet dan layanan Microsoft Edge TTS. Preset karakter menggunakan suara neural Indonesia Ardi/Gadis dengan variasi rate/pitch; ini bukan voice cloning.
