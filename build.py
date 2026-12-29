"""Verify and extract the pinned application archive; artwork media lives on R2."""
import hashlib
import json
import pathlib
import shutil
import subprocess
import zipfile

root = pathlib.Path(__file__).resolve().parent
manifest = json.loads((root / "release.json").read_text())
archive = root / ".site-release.zip"
output = root / "dist"
subprocess.run([
    "curl", "--fail", "--location", "--retry", "4", "--retry-delay", "2",
    "--output", str(archive), manifest["url"],
], check=True)
if archive.stat().st_size != manifest["bytes"]:
    raise RuntimeError("Release size mismatch")
if hashlib.sha256(archive.read_bytes()).hexdigest() != manifest["sha256"]:
    raise RuntimeError("Release checksum mismatch")
if output.exists():
    shutil.rmtree(output)
output.mkdir()
with zipfile.ZipFile(archive) as source:
    for item in source.infolist():
        if not (output / item.filename).resolve().is_relative_to(output.resolve()):
            raise RuntimeError("Unsafe archive path")
    source.extractall(output)
archive.unlink()
assert (output / "index.html").is_file()
assert not (output / "admin.js").exists()
assert not (output / "evidence").exists()
print("Static website assembled:", manifest["version"])
