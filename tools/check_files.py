"""Check this archive against its SHA-256 manifest. No external tools required."""
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
manifest = ROOT / "SHA256SUMS"
seen = set()
for line in manifest.read_text(encoding="utf8").splitlines():
    digest, rel = line.split("  ", 1)
    f = ROOT / rel
    if not f.resolve().is_relative_to(ROOT) or rel in seen or not f.is_file() or f.is_symlink():
        raise SystemExit(f"Invalid or missing file: {rel}")
    seen.add(rel)
    h = hashlib.sha256()
    with f.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    if h.hexdigest() != digest:
        raise SystemExit(f"Digest mismatch: {rel}")
if not seen:
    raise SystemExit("Empty manifest")
print(f"SHA-256 verified: {len(seen)} files")

