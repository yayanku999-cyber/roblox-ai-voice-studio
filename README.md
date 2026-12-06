# Roblox AI Voice Studio

Aplikasi web TTS Bahasa Indonesia dengan preset karakter pria/wanita, emosi, pemutar audio, dan unduhan MP3.

## Menjalankan di komputer
1. Install Python 3.10 atau lebih baru.
2. Ekstrak ZIP ini.
3. Buka terminal di folder proyek.
4. Jalankan:
   ```bash
   pip install -r requirements.txt
   uvicorn app:app --host 0.0.0.0 --port 8000
   ```
5. Buka `http://127.0.0.1:8000`.

## Mengakses dari HP Android
Komputer dan HP harus berada pada jaringan Wi-Fi yang sama. Jalankan server dengan `--host 0.0.0.0`, lalu buka alamat IP lokal komputer, misalnya `http://192.168.1.10:8000` dari Chrome Android. Untuk akses dari internet, deploy server ke layanan hosting Python yang mendukung FastAPI.

## Catatan
- Perlu koneksi internet saat membuat suara karena `edge-tts` mengakses layanan TTS online.
- Output berupa MP3 dan tombol unduh menggunakan mekanisme unduhan browser; Android biasanya menyimpannya di folder Download/Unduhan.
- Preset karakter adalah variasi gaya melalui pengaturan nada/kecepatan pada suara neural Indonesia, bukan suara resmi Roblox atau kloning suara tertentu.
- Tidak ada batas karakter buatan di kolom teks. Teks sangat panjang bisa dibatasi oleh layanan TTS atau waktu proses; untuk naskah ekstrem, bagi menjadi beberapa bagian.
- Untuk penggunaan publik/komersial, periksa ketentuan layanan penyedia TTS.
