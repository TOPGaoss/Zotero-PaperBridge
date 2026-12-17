"""Build a local XPI pointing to this machine's Python and helper."""
from pathlib import Path
import json
import sys
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent
python = Path(sys.executable).with_name("pythonw.exe")
if not python.exists():
    raise SystemExit("Use Python for Windows with pythonw.exe installed.")
paths = [str(python), str(root / "openpdf.py")]
prefix = "const [PYTHONW, BRIDGE] = " + json.dumps(paths) + ";\n"
with ZipFile(root / "PaperBridge-local.xpi", "w", ZIP_DEFLATED) as package:
    package.write(root / "manifest.json", "manifest.json")
    package.writestr("bootstrap.js", prefix + (root / "bootstrap.js").read_text(encoding="utf8"))
print("Created PaperBridge-local.xpi")
