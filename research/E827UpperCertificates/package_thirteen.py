#!/usr/bin/env python3
"""Package the full import closure of a Lean proof with a pinned, portable replay helper."""
import argparse
from collections import defaultdict
import gzip
import io
import json
from pathlib import Path
import tarfile
import tempfile

from replay_thirteen import FC_REVISION, TOOLCHAIN, digest, external, import_header, module_path


def build(args):
    here = Path(__file__).resolve().parent
    roots = [*args.source_dir, here.parent, here / "Geometric", here / "HardKernel",
             Path("/private/tmp/e827-upper-complete/generated")]
    verified = args.verified_dir if args.verified_dir is not None else here / "HardKernel" / "verified"
    archived = defaultdict(list)
    archives = sorted(verified.glob("*.tar.gz"))
    hashes_file = verified / "SHA256SUMS"
    if hashes_file.is_file():
        hashes = {}
        for line in hashes_file.read_text().splitlines():
            checksum, filename = line.split(maxsplit=1)
            hashes[filename.lstrip("*")] = checksum
        if set(hashes) != {archive.name for archive in archives}:
            raise ValueError(f"Hard archive names differ from {hashes_file}")
        for archive in archives:
            if digest(archive.read_bytes()) != hashes[archive.name]:
                raise ValueError(f"Hard archive hash mismatch: {archive}")
    for archive in archives:
        with tarfile.open(archive, "r:gz") as tar:
            for entry in tar:
                if entry.name.endswith(".lean") and entry.isfile():
                    archived[entry.name].append((str(archive) + ":" + entry.name, tar.extractfile(entry).read()))
    contents = {}
    records = []
    pending = []
    ignored_conflicts = []
    def visit(name):
        if name in contents:
            return
        if name in pending:
            raise ValueError("Cyclic import: " + " -> ".join([*pending, name]))
        relative = module_path(name, ".lean")
        matches = [(str(root / relative), (root / relative).read_bytes()) for root in roots if (root / relative).is_file()]
        matches.extend(archived.get(relative.as_posix(), []))
        if not matches:
            raise FileNotFoundError(f"Missing {name} (import chain {' -> '.join([*pending, name])})")
        origin, body = matches[0]
        conflict = [location for location, other in matches[1:] if other != body]
        if conflict:
            detail = f"Different contents for {name}: choosing {origin} over {', '.join(conflict)}"
            if not args.prefer_first:
                raise ValueError(detail + "; use explicit --source-dir priority and --prefer-first to resolve")
            ignored_conflicts.append(detail)
        pending.append(name)
        deps = import_header(body.decode("utf-8"))
        for dep in deps:
            if not external(dep):
                visit(dep)
        pending.pop()
        contents[name] = body
        records.append({"name": name, "imports": deps, "sha256": digest(body)})
    if external(args.module):
        raise ValueError("The entry point must be a project module")
    visit(args.module)
    for message in ignored_conflicts:
        print(message)
    replay = (here / "replay_thirteen.py").read_bytes()
    manifest = {"format": 1, "root": args.module, "formal_conjectures": FC_REVISION,
                "lean_toolchain": TOOLCHAIN, "replay_sha256": digest(replay), "modules": records}
    envelope = {
        "manifest.json": (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode(),
        "modules.txt": "".join(name + "\n" for name in contents).encode(),
        "replay_thirteen.py": replay,
    }
    dst = args.output.resolve()
    dst.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dst, prefix=".building-") as temp:
        stage = Path(temp)
        with (stage / "sources.tar.gz").open("wb") as fil, gzip.GzipFile(filename="", mode="wb", fileobj=fil, mtime=0) as gz:
            with tarfile.open(fileobj=gz, mode="w|", format=tarfile.USTAR_FORMAT) as tar:
                def add(path, body):
                    ent = tarfile.TarInfo(path)
                    ent.size = len(body)
                    ent.mode = 0o644
                    tar.addfile(ent, io.BytesIO(body))
                for name, body in contents.items():
                    add("src/" + module_path(name, ".lean").as_posix(), body)
                for name, body in envelope.items():
                    add(name, body)
        for name, body in envelope.items():
            (stage / name).write_bytes(body)
        for name in [*envelope, "sources.tar.gz"]:
            (stage / name).replace(dst / name)
    print(f"Packed {len(contents)} modules for {args.module}.")
    print(f"{digest((dst / 'sources.tar.gz').read_bytes())}  {dst / 'sources.tar.gz'}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--module", default="Erdos827Thirteen", help="root module of the import closure")
    ap.add_argument("--output", type=Path, required=True, help="directory for sources.tar.gz, manifest, module order and replay helper")
    ap.add_argument("--source-dir", action="append", type=Path, default=[],
                    help="additional source root, e.g. unpacked verified proofs (repeatable; searched first)")
    ap.add_argument("--verified-dir", type=Path, help="directory of verified hard-kernel tarballs to read directly")
    ap.add_argument("--prefer-first", action="store_true",
                    help="allow conflicting copies and print each decision; roots precede verified tarballs")
    args = ap.parse_args()
    try:
        build(args)
    except (OSError, ValueError, tarfile.TarError) as error:
        ap.exit(1, f"Packaging failed: {error}\n")


if __name__ == "__main__":
    main()
