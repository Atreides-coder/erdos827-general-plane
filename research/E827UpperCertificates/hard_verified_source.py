"""Save exactly the Lean sources of a successfully compiled chamber as a deterministic tarball."""
import argparse
import gzip
import io
from pathlib import Path
import re
import tarfile


def save(mask, modules, archive):
    roots=[p.resolve() for p in modules]
    def locate(filename):
        return next((p/filename for p in roots if (p/filename).is_file()),None)
    final='HardKernel'+str(mask)
    final_log=locate(final+'.log')
    expected=f"'E827Hard.M{mask}.no_inputs' depends on axioms: [propext, Classical.choice, Quot.sound]"
    if final_log is None or expected not in final_log.read_text():raise ValueError('Final checked axiom report missing')
    order=[];seen=set()
    def visit(mod):
        if mod in seen:return
        seen.add(mod)
        source=locate(mod+'.lean')
        obj=locate(mod+'.olean')
        if source is None or obj is None:raise FileNotFoundError(mod)
        for dep in re.findall(r'^import (\w+)',source.read_text(),re.M):
            if dep.startswith('Hard'):visit(dep)
        order.append((mod,source))
    visit(final)
    selected=f"HardSelected{mask}"
    slog=locate(selected+".log")
    sexpected=f"'E827Hard.M{mask}.no_selected_inputs' depends on axioms: [propext, Classical.choice, Quot.sound]"
    if slog and sexpected in slog.read_text() and locate(selected+".olean"):
        visit(selected)
        expected += "\n"+sexpected
    tarball=io.BytesIO()
    with tarfile.open(fileobj=tarball,mode='w',format=tarfile.USTAR_FORMAT) as tf:
        def add(filename,body):
            f=tarfile.TarInfo(filename);f.size=len(body);f.mtime=0;f.mode=0o644
            tf.addfile(f,io.BytesIO(body))
        for name,path in order:add(name+'.lean',path.read_bytes())
        add('modules.txt',(''.join(name+'\n' for name,_ in order)).encode())
        add('axioms.txt',(expected+'\n').encode())
    archive.parent.mkdir(parents=True,exist_ok=True)
    archive.write_bytes(gzip.compress(tarball.getvalue(),compresslevel=9,mtime=0))
    print(f'{len(order)} checked sources in {archive} ({archive.stat().st_size} bytes)')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('mask',type=int)
    ap.add_argument('--modules',type=Path,nargs='+',required=True)
    ap.add_argument('--archive',type=Path,required=True);a=ap.parse_args();save(a.mask,a.modules,a.archive)
