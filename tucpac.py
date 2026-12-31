#!/usr/bin/env python3
# Tucpac (fork/port clean-room, GPL-3.0)
# Terinspirasi workflow CanCut oleh thumanggors (https://github.com/thumanggors/cancut,
# GPL-3.0). Kode ini ditulis ulang dari nol untuk Linux: web UI lokal + FFmpeg.
# Tidak menyalin kode/aset repo asal. Lisensi: GPL-3.0-only.
import argparse, json, os, re, shutil, subprocess, sys, threading, urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MEDIA = ROOT / "proyek" / "media"
HASIL = ROOT / "hasil"
RASIO = {"9:16": (1080, 1920), "16:9": (1920, 1080), "1:1": (1080, 1080), "4:5": (1080, 1350)}

def font():
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
        if Path(p).exists():
            return p
    return None

def esc_drawtext(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'").replace("%", "\\%")

def ekspor(klip, keluar, rasio="9:16", srt=None, teks=None, teks_durasi=3.0):
    """klip: list dict {file, mulai, akhir} detik. Gabung+potong+rasio+teks+subtitle -> MP4."""
    if not klip:
        raise ValueError("Tidak ada klip di timeline")
    w, h = RASIO.get(rasio, (1080, 1920))
    inp, fc, labels = [], [], []
    for i, k in enumerate(klip):
        f = Path(k["file"])
        if not f.exists():
            raise FileNotFoundError(f"Berkas klip tidak ada: {f}")
        inp += ["-i", str(f)]
        mulai = float(k.get("mulai") or 0)
        akhir = k.get("akhir")
        trim = f"trim=start={mulai}" + (f":end={float(akhir)}" if akhir else "")
        fc.append(f"[{i}:v]{trim},setpts=PTS-STARTPTS,scale={w}:{h}:force_original_aspect_ratio=decrease,"
                  f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:black,fps=30,setsar=1[v{i}]")
        atrim = f"atrim=start={mulai}" + (f":end={float(akhir)}" if akhir else "")
        fc.append(f"[{i}:a]{atrim},asetpts=PTS-STARTPTS,aresample=48000[a{i}]")
        labels.append(f"[v{i}][a{i}]")
    fc.append("".join(labels) + f"concat=n={len(klip)}:v=1:a=1[vcat][acat]")
    cur = "[vcat]"
    if teks:
        fnt = font()
        fp = f"fontfile={fnt}:" if fnt else ""
        fc.append(f"{cur}drawtext={fp}text='{esc_drawtext(teks)}':fontsize={max(36, w//18)}:"
                  f"fontcolor=white:borderw=4:bordercolor=black:box=1:boxcolor=black@0.55:boxborderw=18:x=(w-text_w)/2:y=h*0.16:"
                  f"enable='lt(t,{float(teks_durasi)})'[vteks]")
        cur = "[vteks]"
    if srt:
        srtp = Path(srt)
        if not srtp.exists():
            raise FileNotFoundError(f"Berkas SRT tidak ada: {srtp}")
        style = "FontSize=22,Bold=1,PrimaryColour=&HFFFFFF,OutlineColour=&H000000,BorderStyle=1,Outline=3,Alignment=2,MarginV=90"
        fc.append(f"{cur}subtitles='{str(srtp).replace(chr(39), chr(92)+chr(39))}':force_style='{style}'[vsub]")
        cur = "[vsub]"
    keluar = Path(keluar); keluar.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error"] + inp + [
        "-filter_complex", ";".join(fc), "-map", cur, "-map", "[acat]",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(keluar)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("FFmpeg gagal: " + r.stderr.strip()[-800:])
    return keluar

UI = """<!doctype html><html lang="id"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tucpac</title><style>
body{margin:0;font-family:system-ui,sans-serif;background:#10141c;color:#e8ecf3}
header{padding:14px 20px;background:#171d29;display:flex;gap:12px;align-items:center}
header b{font-size:20px}.tag{font-size:12px;color:#8fa3bf}
main{display:grid;grid-template-columns:1fr 340px;gap:14px;padding:14px}
.card{background:#171d29;border:1px solid #26314a;border-radius:12px;padding:14px}
button{background:#2f7cf6;color:#fff;border:0;border-radius:8px;padding:9px 14px;cursor:pointer}
button.alt{background:#26314a}input,select{background:#0d1119;color:#e8ecf3;border:1px solid #26314a;border-radius:8px;padding:8px}
video{width:100%;max-height:52vh;background:#000;border-radius:10px}
.klip{display:flex;gap:8px;align-items:center;background:#0d1119;border:1px solid #26314a;border-radius:10px;padding:10px;margin:8px 0}
.klip input{width:74px}.grow{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
label{display:block;font-size:13px;color:#8fa3bf;margin:10px 0 4px}
#status{white-space:pre-wrap;font-size:13px;color:#a9f0c0}
@media(max-width:820px){main{grid-template-columns:1fr}}
</style></head><body>
<header><b>✂️ Tucpac</b><span class="tag">fork/port clean-room GPL-3.0 · terinspirasi CanCut (thumanggors) · lokal, tanpa akun, tanpa watermark</span></header>
<main>
<section class="card"><h3>Pratinjau</h3><video id="prev" controls></video>
<h3>Timeline</h3><div id="timeline"></div>
<p class="tag">Impor video, atur mulai/akhir tiap klip (detik), urutan dari atas ke bawah digabung saat ekspor.</p></section>
<aside class="card"><h3>Impor media</h3>
<input type="file" id="file" accept="video/*,.srt" multiple>
<button onclick="unggah()">Impor</button>
<div id="media"></div>
<label>Teks hook (detik pertama)</label><input id="teks" style="width:100%" placeholder="mis. Kulkasnya mogok?!">
<label>Durasi teks (detik)</label><input id="teksdur" type="number" value="3" min="0.5" step="0.5">
<label>Subtitle SRT (nama berkas terimpor, kosongkan bila tidak)</label><input id="srt" style="width:100%" placeholder="subtitle.srt">
<label>Rasio ekspor</label><select id="rasio"><option>9:16</option><option>16:9</option><option>1:1</option><option>4:5</option></select>
<label>Nama hasil</label><input id="nama" value="hasil-tucpac.mp4" style="width:100%">
<p><button onclick="ekspor()">Ekspor MP4</button></p><div id="status"></div>
</aside></main>
<script>
let klip=[];
async function muatMedia(){let r=await fetch('/api/media');let d=await r.json();
 document.getElementById('media').innerHTML=d.map(m=>`<div class="klip"><span class="grow">${m}</span>
 ${m.endsWith('.srt')?`<button class="alt" onclick="document.getElementById('srt').value='${m}'">Pakai SRT</button>`
 :`<button class="alt" onclick="pratinjau('${m}')">Lihat</button><button onclick="tambah('${m}')">+ Timeline</button>`}</div>`).join('')||'<p class="tag">Belum ada media.</p>'}
function pratinjau(m){document.getElementById('prev').src='/media/'+encodeURIComponent(m)}
function tambah(m){klip.push({file:m,mulai:0,akhir:''});gambar()}
function gambar(){document.getElementById('timeline').innerHTML=klip.map((k,i)=>`<div class="klip"><b>${i+1}</b>
 <span class="grow">${k.file}</span>
 <input type="number" step="0.1" min="0" value="${k.mulai}" onchange="klip[${i}].mulai=this.value" title="mulai (detik)">
 <input type="number" step="0.1" min="0" value="${k.akhir}" placeholder="akhir" onchange="klip[${i}].akhir=this.value" title="akhir (detik)">
 <button class="alt" onclick="geser(${i},-1)">↑</button><button class="alt" onclick="geser(${i},1)">↓</button>
 <button class="alt" onclick="klip.splice(${i},1);gambar()">✕</button></div>`).join('')||'<p class="tag">Timeline kosong.</p>'}
function geser(i,d){let j=i+d;if(j<0||j>=klip.length)return;[klip[i],klip[j]]=[klip[j],klip[i]];gambar()}
async function unggah(){let f=document.getElementById('file').files;if(!f.length)return;
 for(let x of f){await fetch('/api/unggah?nama='+encodeURIComponent(x.name),{method:'POST',body:x})}
 muatMedia()}
async function ekspor(){let s=document.getElementById('status');s.textContent='Mengekspor…';
 let body={klip,teks:document.getElementById('teks').value,teks_durasi:+document.getElementById('teksdur').value,
 srt:document.getElementById('srt').value,rasio:document.getElementById('rasio').value,nama:document.getElementById('nama').value};
 let r=await fetch('/api/ekspor',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
 let d=await r.json();s.innerHTML=d.ok?`Selesai: <a href="/hasil/${encodeURIComponent(d.nama)}" style="color:#7db4ff">${d.nama}</a>`:'Gagal: '+d.error}
muatMedia();gambar();
</script></body></html>"""

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def kirim(self, code, body, ctype="application/json"):
        if isinstance(body, (dict, list)): body = json.dumps(body).encode()
        elif isinstance(body, str): body = body.encode()
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        if u.path == "/": return self.kirim(200, UI, "text/html; charset=utf-8")
        if u.path == "/api/media":
            MEDIA.mkdir(parents=True, exist_ok=True)
            return self.kirim(200, sorted(p.name for p in MEDIA.iterdir() if p.is_file()))
        for awalan, folder in [("/media/", MEDIA), ("/hasil/", HASIL)]:
            if u.path.startswith(awalan):
                nama = Path(urllib.parse.unquote(u.path[len(awalan):])).name
                f = folder / nama
                if f.exists(): return self.kirim(200, f.read_bytes(), "video/mp4")
                return self.kirim(404, {"error": "tidak ditemukan"})
        return self.kirim(404, {"error": "tidak ditemukan"})
    def do_POST(self):
        u = urllib.parse.urlparse(self.path)
        n = int(self.headers.get("Content-Length") or 0)
        data = self.rfile.read(n) if n else b""
        if u.path == "/api/unggah":
            nama = Path(urllib.parse.parse_qs(u.query).get("nama", ["media.mp4"])[0]).name
            MEDIA.mkdir(parents=True, exist_ok=True)
            (MEDIA / nama).write_bytes(data)
            return self.kirim(200, {"ok": True, "nama": nama})
        if u.path == "/api/ekspor":
            try:
                b = json.loads(data or b"{}")
                klip = [{"file": str(MEDIA / Path(k["file"]).name), "mulai": k.get("mulai") or 0,
                         "akhir": k.get("akhir") or None} for k in b.get("klip", [])]
                nama = Path(b.get("nama") or "hasil-tucpac.mp4").name
                srt = str(MEDIA / Path(b["srt"]).name) if b.get("srt") else None
                ekspor(klip, HASIL / nama, b.get("rasio", "9:16"), srt,
                       b.get("teks") or None, b.get("teks_durasi") or 3)
                return self.kirim(200, {"ok": True, "nama": nama})
            except Exception as e:
                return self.kirim(200, {"ok": False, "error": str(e)})
        return self.kirim(404, {"error": "tidak ditemukan"})

def main():
    ap = argparse.ArgumentParser(description="Tucpac (fork/port clean-room GPL-3.0)")
    sub = ap.add_subparsers(dest="cmd")
    s = sub.add_parser("jalan", help="jalankan web UI lokal")
    s.add_argument("--port", type=int, default=8765)
    e = sub.add_parser("ekspor", help="ekspor dari terminal")
    e.add_argument("--klip", action="append", required=True, help="file[:mulai[:akhir]] detik, ulangi untuk gabung")
    e.add_argument("--srt"); e.add_argument("--teks"); e.add_argument("--teks-durasi", type=float, default=3)
    e.add_argument("--rasio", default="9:16", choices=list(RASIO))
    e.add_argument("--keluar", required=True)
    a = ap.parse_args()
    if a.cmd == "ekspor":
        klip = []
        for spec in a.klip:
            m = re.match(r"^(.*?)(?::([\d.]+))?(?::([\d.]+))?$", spec)
            klip.append({"file": m.group(1), "mulai": float(m.group(2) or 0),
                         "akhir": float(m.group(3)) if m.group(3) else None})
        out = ekspor(klip, a.keluar, a.rasio, a.srt, a.teks, a.teks_durasi)
        print(f"Selesai: {out}")
    else:
        port = getattr(a, "port", 8765) or 8765
        MEDIA.mkdir(parents=True, exist_ok=True); HASIL.mkdir(parents=True, exist_ok=True)
        print(f"Tucpac jalan di http://127.0.0.1:{port}  (Ctrl+C untuk berhenti)")
        ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()

if __name__ == "__main__":
    main()
