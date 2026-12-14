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

## Pakai di GitHub Codespaces
1. Klik **Code → Codespaces → Create codespace on main**.
2. Tunggu sampai pemasangan FFmpeg dan yt-dlp selesai.
3. Di terminal, jalankan `python yt2mp3.py "LINK_VIDEO"`.
4. Klik kanan file MP3 di folder `hasil`, lalu pilih **Download**.

YouTube kadang memblokir server seperti Codespaces. Jika itu terjadi, jalankan di komputer sendiri.
