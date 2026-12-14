#!/usr/bin/env python3
"""Ubah video YouTube menjadi MP3.

Gunakan hanya untuk video milik sendiri, berlisensi bebas,
atau yang sudah diizinkan pemiliknya.

Pemakaian: python yt2mp3.py "LINK_VIDEO" ["LINK_LAIN" ...]
"""
import shutil
import sys


def main():
    links = sys.argv[1:]
    if not links:
        sys.exit('Pemakaian: python yt2mp3.py "LINK_VIDEO"')

    if not shutil.which("ffmpeg"):
        sys.exit("FFmpeg belum terpasang atau belum ada di PATH.")

    try:
        from yt_dlp import YoutubeDL
    except ImportError:
        sys.exit("yt-dlp belum terpasang. Jalankan: python -m pip install -U yt-dlp")

    opsi = {
        "format": "bestaudio/best",
        "outtmpl": "hasil/%(title)s.%(ext)s",
        "noplaylist": True,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
    }

    with YoutubeDL(opsi) as ydl:
        ydl.download(links)


if __name__ == "__main__":
    main()
