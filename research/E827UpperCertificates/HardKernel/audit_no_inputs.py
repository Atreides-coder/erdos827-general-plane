"""Check the five archived source closures and optionally replay the compiled no_inputs theorems."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile

MASKS = (34293612544, 34327166976, 34327199744, 34343976960, 34352390144)
REVISION = "9097e2f90e66d2f6244209cb1c07f7120d17ec53"
TOOLCHAIN = "leanprover/lean4:v4.33.1"
AXIOMS = "[propext, Classical.choice, Quot.sound]"
ARCHIVES = Path(__file__).resolve().parent / "verified"
EXTERNAL = {"Init", "Mathlib"}


def archive_closure(mask, digests):
    archive = ARCHIVES / f"HardKernel{mask}.lean.tar.gz"
    if hashlib.sha256(archive.read_bytes()).hexdigest() != digests[archive.name]:
        raise ValueError(f"SHA-256 mismatch in {archive.name}")
    with tarfile.open(archive) as stream:
        entries = {}
        for entry in stream:
            if entry.name in entries or not entry.isfile():
                raise ValueError(f"Invalid or duplicated entry {entry.name}")
            entries[entry.name] = stream.extractfile(entry).read()
    modules = entries["modules.txt"].decode().splitlines()
    if len(modules) != len(set(modules)):
        raise ValueError("Repeated module in build order")
    expected = {m + ".lean" for m in modules} | {"axioms.txt", "modules.txt"}
    if set(entries) != expected:
        raise ValueError(f"Archive entries differ from build manifest in {archive.name}")
    imports = {}
    prior = set()
    for mod in modules:
        if not re.fullmatch(r"Hard[A-Za-z0-9_]+", mod):
            raise ValueError(f"Unexpected module {mod}")
        source = entries[mod + ".lean"].decode()
        deps = re.findall(r"^import ([\w.]+)$", source, re.M)
        if not deps:
            raise ValueError(f"Missing expected standard import header in {mod}")
        local = [d for d in deps if d.split(".")[0] not in EXTERNAL]
        if not set(local) <= prior:
            raise ValueError(f"Build order or missing local import at {mod}")
        imports[mod] = local
        prior.add(mod)
    reached = set()
    def visit(mod):
        if mod not in reached:
            reached.add(mod)
            for dep in imports[mod]:
                visit(dep)
    visit(f"HardKernel{mask}")
    full = frozenset(reached)
    visit(f"HardSelected{mask}")
    if reached != set(modules):
        raise ValueError(f"Disconnected module in {archive.name}")
    expected_axioms = f"'E827Hard.M{mask}.no_inputs' depends on axioms: {AXIOMS}"
    if expected_axioms not in entries["axioms.txt"].decode().splitlines():
        raise ValueError(f"Missing axiom attestation for {mask}")
    return full, expected_axioms


def replay(objects, fc, expected):
    fc = fc.resolve()
    base = os.environ.copy()
    base.pop("ELAN_TOOLCHAIN", None)
    base.pop("LEAN_PATH", None)
    def output(cmd):
        return subprocess.check_output(cmd, cwd=fc, env=base, text=True).strip()
    if output(["git","rev-parse","HEAD"]) != REVISION or (fc/"lean-toolchain").read_text().strip() != TOOLCHAIN:
        raise ValueError("The requested Formal Conjectures checkout or Lean toolchain does not match")
    base["LEAN_PATH"] = os.pathsep.join([*(str(p.resolve()) for p in objects), output(["lake","env","printenv","LEAN_PATH"])])
    prefix = Path(output(["lake","env","lean","--print-prefix"]))
    source = "\n".join([*(f"import HardKernel{m}" for m in MASKS), *(f"#print axioms E827Hard.M{m}.no_inputs" for m in MASKS)]) + "\n"
    with tempfile.TemporaryDirectory(prefix="e827-five-full-") as temp:
        audit = Path(temp)/"AuditFiveNoInputs.lean"
        audit.write_text(source)
        text = subprocess.check_output([prefix/"bin"/"lean","-j1","-R",temp,audit],cwd=fc,env=base,text=True)
        if text.strip().splitlines() != expected:
            raise ValueError(f"Unexpected direct axiom audit output:\n{text}")
        print(text.strip(), flush=True)
    for mask in MASKS:
        cmd = [prefix/"bin"/"leanchecker","--verbose",f"HardKernel{mask}"]
        subprocess.run(cmd,cwd=fc,env=base,check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--olean-dir",action="append",type=Path,default=[])
    parser.add_argument("--formal-conjectures",type=Path)
    args = parser.parse_args()
    if bool(args.olean_dir) != bool(args.formal_conjectures):
        parser.error("Pass both the checkout and the object search path for a Lean replay")
    sums = {name:sha for sha,name in (line.split() for line in (ARCHIVES/"SHA256SUMS").read_text().splitlines())}
    all_axioms = []
    for mask in MASKS:
        closure, axioms = archive_closure(mask,sums)
        print(f"{mask}: {len(closure)} modules in the full no_inputs import closure",flush=True)
        all_axioms.append(axioms)
        for module in closure:
            if args.olean_dir and not any((p/(module+".olean")).is_file() for p in args.olean_dir):
                raise FileNotFoundError(f"Existing object required for {module}")
    if args.formal_conjectures:
        replay(args.olean_dir,args.formal_conjectures,all_axioms)


if __name__ == "__main__":
    main()
