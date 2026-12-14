# yt2mp3

Ubah video YouTube menjadi MP3 di komputer sendiri.
Gunakan hanya untuk video milik sendiri, berlisensi bebas, atau yang sudah diizinkan pemiliknya.

## Persiapan
1. Pasang Python 3 versi terbaru.
2. Pasang FFmpeg
   - Windows: `winget install ffmpeg`
   - macOS: `brew install ffmpeg`
   - Ubuntu/Debian: `sudo apt install ffmpeg`
3. Unduh repo ini, lalu di dalam foldernya jalankan `python -m pip install -U -r requirements.txt`

Di macOS/Linux, perintahnya mungkin `python3`.

## Pemakaian
    python yt2mp3.py "https://youtube.com/watch?v=ID_VIDEO"

Hasil MP3 tersimpan di folder `hasil/`.

## Jika gagal
Perbarui yt-dlp: `python -m pip install -U yt-dlp`.
Versi terbaru juga bisa membutuhkan runtime JavaScript seperti Deno.
