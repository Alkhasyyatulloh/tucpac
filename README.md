# Tucpac

![Demo Tucpac](demo.gif)

[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-blue.svg)](LICENSE)

**Tucpac** adalah editor video sederhana untuk Linux: impor video, potong dan gabung klip di timeline, tambah teks hook, bakar subtitle SRT, pilih rasio 9:16 / 16:9 / 1:1 / 4:5, lalu ekspor MP4. Lokal, tanpa akun, tanpa watermark.

Tucpac adalah fork/port clean-room yang terinspirasi workflow [CanCut](https://github.com/thumanggors/cancut) karya thumanggors (GPL-3.0), yang saat ini hanya tersedia untuk Windows dan Android. Kode Tucpac ditulis ulang dari nol untuk Linux (web UI lokal + FFmpeg) dan tidak menyalin kode atau aset CanCut.

## Cara menjalankan

Syarat: Python 3.10+ dan FFmpeg.

```bash
python3 tucpac.py jalan
# buka http://127.0.0.1:8765
```

Ekspor dari terminal:

```bash
python3 tucpac.py ekspor \
  --klip video.mp4:0:5 --klip video.mp4:5:10 \
  --srt subtitle.srt --teks "Hook di detik pertama" \
  --rasio 9:16 --keluar hasil.mp4
```

Format `--klip file[:mulai[:akhir]]` dalam detik; ulangi untuk menggabungkan klip.

## Fitur

- Impor video dan SRT lewat web UI lokal
- Timeline: potong (mulai/akhir), urutkan, hapus klip
- Teks hook dengan latar semi-transparan
- Subtitle SRT terbakar (burn-in)
- Rasio 9:16, 16:9, 1:1, 4:5; ekspor MP4 H.264 + AAC 1080p 30 fps

## Batas dibanding CanCut Windows

Belum ada efek/filter/transisi, subtitle otomatis, hapus latar, musik bawaan, atau Agent AI. Tucpac fokus workflow inti edit pendek di Linux.

---

## English

**Tucpac** is a simple Linux video editor: import videos, trim and join clips on a timeline, add a hook text, burn SRT subtitles, pick 9:16 / 16:9 / 1:1 / 4:5, and export MP4. Local, no account, no watermark.

Tucpac is a clean-room fork/port inspired by the workflow of [CanCut](https://github.com/thumanggors/cancut) by thumanggors (GPL-3.0), currently Windows/Android only. Tucpac code was rewritten from scratch for Linux (local web UI + FFmpeg); no CanCut code or assets were copied.

Run: `python3 tucpac.py jalan`, then open http://127.0.0.1:8765. Requires Python 3.10+ and FFmpeg.

## Attribution

- Terinspirasi CanCut oleh thumanggors — https://github.com/thumanggors/cancut (GPL-3.0)
- FFmpeg — https://ffmpeg.org (LGPL/GPL sesuai build)
- Tucpac oleh Al Kh

## Donate

Dukung pengembangan Tucpac via PayPal: **alkhasyatulloh14@gmail.com**

## License

GPL-3.0-only. Lihat [LICENSE](LICENSE).
