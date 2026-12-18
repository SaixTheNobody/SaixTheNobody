"""Mette la foto profilo GitHub nel cerchio del dialogo della scena del computer.

Legge assets/pc-saix.template.svg, scarica la foto profilo attuale e scrive
assets/pc-saix.svg. Solo libreria standard: gira anche nelle GitHub Actions.

  python3 scripts/avatar.py                 # scarica la foto di SaixTheNobody
  python3 scripts/avatar.py foto.jpg        # usa un file locale
"""
import base64, pathlib, sys, urllib.request

USER = "SaixTheNobody"
ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "assets" / "pc-saix.template.svg"
OUT = ROOT / "assets" / "pc-saix.svg"

def mime(data):
    if data[:8] == b"\x89PNG\r\n\x1a\n": return "image/png"
    if data[:3] == b"\xff\xd8\xff": return "image/jpeg"
    if data[:4] == b"GIF8": return "image/gif"
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP": return "image/webp"
    sys.exit("formato immagine non riconosciuto")

if len(sys.argv) > 1:
    data = pathlib.Path(sys.argv[1]).read_bytes()
else:
    url = f"https://avatars.githubusercontent.com/{USER}?size=240"
    with urllib.request.urlopen(url, timeout=30) as r:
        data = r.read()

uri = f"data:{mime(data)};base64,{base64.b64encode(data).decode()}"
svg = TEMPLATE.read_text(encoding="utf-8").replace("__AVATAR__", uri)
old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
if svg != old:
    OUT.write_text(svg, encoding="utf-8")
    print("pc-saix.svg aggiornato")
else:
    print("foto invariata")
