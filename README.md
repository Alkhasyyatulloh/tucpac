# Tucpac

![Demo Tucpac](demo.gif)

**Editor video open source untuk Linux, ditulis dengan Python + FFmpeg.**
**A free, open-source video editor for Linux, written in Python + FFmpeg.**

Tanpa watermark. Tanpa akun. Berkasmu tetap di perangkatmu.
No watermark. No account needed. Your files stay on your device.

[📱💻 Install cepat](#-install-cepat) • [⚡ Highlights](#-highlights) • [✨ Showcase](#-showcase) • [📋 Features](#-features) • [🧵 How it works](#-how-it-works) • [❓ FAQ](#-faq) • [💬 Community](#-community) • [💖 Donate](#-support-tucpac)

[![License: GPL-3.0](https://img.shields.io/github/license/Alkhasyyatulloh/tucpac?color=D73A49)](LICENSE)
[![Stars](https://img.shields.io/github/stars/Alkhasyyatulloh/tucpac?color=E3B341&logo=github&logoColor=white)](https://github.com/Alkhasyyatulloh/tucpac/stargazers)
[![Forks](https://img.shields.io/github/forks/Alkhasyyatulloh/tucpac?color=8250DF&logo=github&logoColor=white)](https://github.com/Alkhasyyatulloh/tucpac/forks)
[![Last update](https://img.shields.io/github/last-commit/Alkhasyyatulloh/tucpac?color=0E8A16)](https://github.com/Alkhasyyatulloh/tucpac/commits)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org)
[![FFmpeg](https://img.shields.io/badge/FFmpeg-007808?logo=ffmpeg&logoColor=white)](https://ffmpeg.org)
[![Platform](https://img.shields.io/badge/platform-Linux%20%7C%20Android%20Termux-FCC624?logo=linux&logoColor=black)](#-install-cepat)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-FF6B35)](#-community)

Bahasa Indonesia • [English](#english)

> **Tucpac** adalah fork/port clean-room yang terinspirasi workflow [CanCut](https://github.com/thumanggors/cancut) karya thumanggors (GPL-3.0), editor video open source yang saat ini tersedia untuk Windows dan Android. Karena belum ada build Linux resmi, Tucpac membawa workflow edit inti yang sama ke Linux: kode ditulis ulang dari nol sebagai web UI lokal + FFmpeg, tanpa menyalin kode atau aset CanCut.

## 📱💻 Install cepat

Tucpac tidak punya installer/APK; jalankan langsung dari source. Cukup Python 3.10+, FFmpeg, dan Git.

### 💻 PC Linux

Install syaratnya dulu sesuai distro:

```bash
# Ubuntu / Debian
sudo apt update && sudo apt install -y python3 ffmpeg git

# Fedora
sudo dnf install -y python3 ffmpeg git

# Arch Linux
sudo pacman -S --needed python ffmpeg git
```

Lalu unduh dan jalankan Tucpac:

```bash
git clone https://github.com/Alkhasyyatulloh/tucpac.git
cd tucpac
python3 tucpac.py jalan
```

Buka **http://127.0.0.1:8765** di browser. Impor video, susun klip di timeline, lalu tekan **Ekspor MP4**. Hasil ekspor tersimpan di folder `hasil/`. Tekan `Ctrl+C` di terminal untuk berhenti.

### 📱 Android HP (Termux)

Belum ada APK Tucpac; di HP jalankan lewat [Termux](https://termux.dev) resmi. Install Termux dari **F-Droid** atau [GitHub releases Termux](https://github.com/termux/termux-app/releases) — jangan pakai versi Play Store lama karena sudah tidak diperbarui.

Buka Termux, lalu jalankan:

```bash
pkg update
pkg install python ffmpeg git
git clone https://github.com/Alkhasyyatulloh/tucpac.git
cd tucpac
python tucpac.py jalan
```

Buka **http://127.0.0.1:8765** di browser HP yang sama. Biarkan Termux tetap berjalan selama mengedit/ekspor.

Catatan jujur di HP:

- Ekspor di HP lebih lambat daripada PC, apalagi video panjang/resolusi besar; mulai dari klip pendek dulu.
- Hasil ekspor tersimpan di folder `hasil/` di dalam folder `tucpac` Termux.
- Bila ingin mengambil video dari penyimpanan HP atau menyimpan hasil ke galeri, jalankan `termux-setup-storage` sekali dan izinkan akses penyimpanan, lalu salin berkas dari/ke `~/storage/shared/`.

### 🪟 Windows

Tucpac fokus Linux dan Android lewat Termux. Di Windows, pakai editor asalnya, [CanCut](https://github.com/thumanggors/cancut), yang menyediakan installer Windows dan APK Android resmi.

## ⚡ Highlights

![Highlight UI Tucpac: pratinjau, impor media, teks hook, rasio, dan timeline](assets/highlight-ui.png)

Potong dan gabung klip di timeline, tambah teks hook dan subtitle, lalu ekspor — semua lokal di Linux, tanpa watermark.

![Animasi demo Tucpac: playhead timeline bergerak, subtitle berganti, progres ekspor berjalan](assets/demo-highlight.gif)

- 🔒 **Berkas tetap di perangkatmu.** Impor, edit, dan ekspor berjalan lokal di komputermu; tidak ada unggahan ke server mana pun.
- 🚫 **Tanpa watermark, tanpa akun.** Semua fitur edit bekerja tanpa sign-in dan hasil ekspor bersih.
- 🐧 **Satu berkas Python untuk Linux.** Tanpa installer, tanpa dependensi pip: cukup Python 3.10+ dan FFmpeg yang sudah ada di distro.
- ✂️ **Workflow edit pendek yang cepat.** Impor video, potong dan gabung klip di timeline, tambah teks hook, bakar subtitle SRT, pilih rasio, ekspor MP4.
- 🤖 **Siap otomasi.** Mode CLI untuk ekspor dari terminal, cocok dirangkai ke pipeline konten dan skrip.

> [!IMPORTANT]
> Antarmuka Tucpac berbahasa Indonesia. Bantuan terjemahan sangat diterima; buka issue dulu sebelum mulai.

## ✨ Showcase

Animasi demo di bagian atas README ini menunjukkan panel editor Tucpac: timeline klip, teks hook, subtitle, pilihan rasio, dan ekspor. Gambar di bawah adalah ilustrasi UI Tucpac dari fitur yang sudah terbukti di versi saat ini, dengan frame pratinjau dari video uji Tucpac.

| Timeline potong & gabung | Subtitle & ekspor |
| --- | --- |
| ![Panel timeline Tucpac](assets/panel-timeline.png) | ![Panel subtitle dan ekspor Tucpac](assets/panel-subtitle-ekspor.png) |
| Atur mulai/akhir tiap klip dalam detik, geser urutan naik/turun, hapus klip yang tidak perlu. | Teks hook di detik pertama, subtitle SRT terbakar, rasio 9:16/16:9/1:1/4:5, hasil MP4 H.264 + AAC 1080p 30 fps. |

## 📦 Download

Tucpac belum menyediakan installer; jalankan langsung dari source.

| Platform | Cara | Syarat |
| --- | --- | --- |
| 🐧 Linux | Clone repo ini, lalu jalankan `tucpac.py` | Python 3.10+ dan FFmpeg |

```bash
git clone https://github.com/Alkhasyyatulloh/tucpac.git
cd tucpac
python3 tucpac.py jalan
# buka http://127.0.0.1:8765
```

1. Jalankan perintah di atas, lalu buka alamat lokalnya di browser.
2. Impor video (dan SRT bila ada), tambahkan klip ke timeline.
3. Atur potongan, teks hook, dan rasio, lalu tekan **Ekspor MP4**.

Ekspor dari terminal (otomasi):

```bash
python3 tucpac.py ekspor \
  --klip video.mp4:0:5 --klip video.mp4:5:10 \
  --srt subtitle.srt --teks "Hook di detik pertama" \
  --rasio 9:16 --keluar hasil.mp4
```

Format `--klip file[:mulai[:akhir]]` dalam detik; ulangi `--klip` untuk menggabungkan beberapa klip.

**Tidak bisa jalan?** Pastikan `python3 --version` menunjukkan 3.10+ dan `ffmpeg -version` terbaca, lalu [laporkan masalahnya](https://github.com/Alkhasyyatulloh/tucpac/issues) dengan nama distro dan pesan errornya.

## 📋 Features

|  |  |
| --- | --- |
| ✂️ **Editing** | Impor video, timeline potong mulai/akhir, urutkan dan hapus klip, gabung banyak klip jadi satu video |
| 🔤 **Teks** | Teks hook berlatar semi-transparan dengan durasi tampil yang bisa diatur |
| 💬 **Subtitle** | Impor berkas SRT dan bakar (burn-in) ke video dengan gaya terbaca kontras tinggi |
| 📐 **Rasio** | 9:16 (Shorts/Reels/TikTok), 16:9, 1:1, 4:5 dengan padding rapi tanpa distorsi |
| 📤 **Ekspor** | MP4 H.264 + AAC, 1080p, 30 fps, faststart untuk putar web |
| 🤖 **Otomasi** | CLI ekspor untuk pipeline konten dan skrip |
| 🔒 **Privasi** | Server hanya bind ke `127.0.0.1`; berkas tidak pernah meninggalkan perangkat |

**Belum ada / roadmap:** efek, filter, dan transisi; subtitle otomatis (speech-to-text); hapus latar tanpa green screen; musik dan efek suara bawaan; text-to-speech; Agent AI; keyframe dan kurva kecepatan; installer Windows/macOS dan APK Android (Android saat ini lewat Termux). Fitur-fitur itu ada di CanCut Windows/Android; di Tucpac masih rencana dan kontribusi sangat diterima.

## 🧵 How it works

Tucpac adalah satu berkas Python standard library (`tucpac.py`) tanpa dependensi pip. Web UI lokal dilayani `http.server` yang hanya bind ke `127.0.0.1`, sehingga editor dibuka di browser tetapi berkas tetap di komputermu. Saat ekspor, Tucpac menyusun filtergraph FFmpeg — trim tiap klip, scale/pad ke rasio tujuan, concat, drawtext untuk teks hook, dan subtitles untuk SRT — lalu FFmpeg berjalan sebagai proses terpisah untuk decoding dan encoding. Mode CLI memakai jalur ekspor yang sama tanpa membuka UI.

## ❓ FAQ

**Benar-benar gratis?**

Ya. Kode Tucpac open source di bawah GPL-3.0 dan hasil ekspor tanpa watermark.

**Apakah videoku diunggah?**

Tidak. Impor, edit, dan ekspor berjalan lokal. Server Tucpac hanya mendengarkan `127.0.0.1`, jadi tidak terbuka ke jaringan.

**Apa bedanya dengan CanCut?**

[CanCut](https://github.com/thumanggors/cancut) adalah editor Rust lengkap untuk Windows dan Android dengan efek, filter, transisi, subtitle otomatis, dan Agent AI. Tucpac adalah port clean-room workflow inti untuk Linux yang ditulis ulang dengan Python + FFmpeg; fitur lanjutan CanCut belum ada di Tucpac (lihat roadmap di Features).

**Apakah ini berhubungan dengan CapCut?**

Tidak. Tucpac proyek independen, tidak berafiliasi dengan CapCut atau ByteDance, dan juga bukan rilis resmi CanCut.

**Kenapa namanya Tucpac?**

Tucpac adalah nama baru untuk versi Linux ini, dipilih agar jelas berbeda dari CanCut asal sambil tetap mengingatkan fungsi potong-editnya.

## 💬 Community

Laporkan bug, usulkan fitur, dan tunjukkan hasil editmu lewat [GitHub Issues](https://github.com/Alkhasyyatulloh/tucpac/issues). Pull request sangat diterima: fork repo ini, buat perubahan kecil yang teruji (sertakan contoh perintah ekspor dan hasil QC), lalu buka PR dengan penjelasan singkat.

## 💖 Support Tucpac

Tucpac gratis, tanpa iklan dan tanpa versi berbayar. Bila Tucpac menghemat waktumu, donasi membantu pengembangan dan bintang membantu orang lain menemukannya.

[💖 Donate via PayPal: alkhasyatulloh14@gmail.com](mailto:alkhasyatulloh14@gmail.com)

---

## English

**Tucpac** is a free, open-source video editor for Linux, written in Python + FFmpeg. No watermark. No account needed. Your files stay on your device.

Tucpac is a clean-room fork/port inspired by the workflow of [CanCut](https://github.com/thumanggors/cancut) by thumanggors (GPL-3.0), a full Rust video editor for Windows and Android. With no official Linux build yet, Tucpac brings the core editing workflow to Linux: import videos, trim and join clips on a timeline, add a hook text, burn SRT subtitles, pick 9:16 / 16:9 / 1:1 / 4:5, and export MP4 H.264 + AAC at 1080p 30 fps. The code was rewritten from scratch as a local web UI plus FFmpeg; no CanCut code or assets were copied.

Run it with Python 3.10+ and FFmpeg installed:

```bash
git clone https://github.com/Alkhasyyatulloh/tucpac.git
cd tucpac
python3 tucpac.py jalan
# open http://127.0.0.1:8765
```

Not there yet: effects, filters and transitions, automatic subtitles, background removal, built-in music, text-to-speech, and an AI agent. Those exist in CanCut for Windows/Android and are on the Tucpac roadmap.

## Attribution

- Terinspirasi CanCut oleh thumanggors — https://github.com/thumanggors/cancut (GPL-3.0)
- FFmpeg — https://ffmpeg.org (LGPL/GPL sesuai build)
- Tucpac oleh Al Kh

## License

Kode Tucpac dilisensikan di bawah [GPL-3.0](LICENSE). Komponen pihak ketiga mempertahankan lisensinya masing-masing, termasuk FFmpeg.
