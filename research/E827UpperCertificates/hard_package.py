"""Rebuild the hard-chamber Lean theorems from portable integer certificates.

No discovery solver is needed. CaDiCaL supplies a candidate RUP trail, converted
to ordinary Lean proof terms. Use --check to compile every emitted module.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import gzip
import json
import os
from pathlib import Path
import subprocess
import sys
from check_hard import check_certificate
from hard_inputs import write_inputs
from hard_resolution import write_resolution
from hard_semantics import specialized

ROOT=Path(__file__).resolve().parent
REPRESENTATIVES=(34293612544,34327166976,34327199744,34343976960,34352390144)
HARD=REPRESENTATIVES+(34327200256,34352382464,34352390656,34352390912,34352391040)

def generate(certificate,out,cadical,shared=None):
    data=json.loads(gzip.decompress(certificate.read_bytes())); m=data["mask"]
    n,cs,_=check_certificate(data)
    out.mkdir(parents=True,exist_ok=True)
    shared=shared or out
    write_inputs(m,shared)
    cnf=out/f"hard{m}.cnf";lrat=out/f"hard{m}.lrat"
    cnf.write_text(f"p cnf {n} {len(cs)}\n"+"".join(" ".join(map(str,c))+" 0\n" for c in cs))
    run=subprocess.run([cadical,"--lrat","--no-binary",str(cnf),str(lrat)],stdout=subprocess.DEVNULL)
    if run.returncode!=20:raise ValueError(f"Unexpected SAT solver status {run.returncode}")
    used,blocks=write_resolution(m,cs,lrat,out)
    subprocess.run([sys.executable,str(ROOT/'export_hard_lean.py'),'--unique-modules','--output',str(out),'--certificate',str(certificate)],check=True)
    rest=specialized(m,data,used,blocks,out)
    stages=[[f"HardForms{m}","HardKernelVars",f"HardSAT{m}"],
            [f"HardInput{m}",*(f"HardFarkas{m}{i:02d}" for i in range((len(data['conflicts'])+99)//100)),*rest[0]],*rest[1:]]
    (out/'stages.json').write_text(json.dumps(stages))
    return stages

def kernel_check(stages,out,checkout,workers,shared,resume=False):
    lib=subprocess.check_output(["lake","env","printenv","LEAN_PATH"],cwd=checkout,text=True).strip()
    env=dict(os.environ,LEAN_PATH=f"{out}:{shared}:{lib}")
    def compile_module(name):
        source=out/f'{name}.lean'
        if not source.exists():source=shared/f'{name}.lean'
        target=out/f'{name}.olean'
        if resume and target.exists():
            imports=[line.split()[1] for line in source.read_text().splitlines() if line.startswith('import ')]
            local_deps=[out/(imp+'.olean') for imp in imports if (out/(imp+'.olean')).exists()]
            if target.stat().st_mtime >= max(p.stat().st_mtime for p in [source,*local_deps]):return
        with (out/f'{name}.log').open('w') as log:
            code=subprocess.run(['lean','-j1','-R',str(source.parent),'-o',str(target),str(source)],cwd=checkout,env=env,stdout=log,stderr=subprocess.STDOUT).returncode
        if code:raise ValueError(f"Lean failed for {name}: {(out/f'{name}.log').read_text()[:3500]}")
        print("checked",name,flush=True)
    for stage in stages:
        with ThreadPoolExecutor(workers) as pool:list(pool.map(compile_module,stage))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('masks',nargs='*',type=int,default=REPRESENTATIVES)
    ap.add_argument('--output',required=True,type=Path)
    ap.add_argument('--shared-inputs',type=Path)
    ap.add_argument('--check',action='store_true')
    ap.add_argument('--workers',type=int,default=1)
    ap.add_argument('--formal-conjectures',required=True,type=Path)
    args=ap.parse_args();fc=args.formal_conjectures.resolve()
    if not (fc/'lean-toolchain').read_text().strip().endswith('v4.33.1'):raise ValueError('Pinned Lean 4.33.1 required')
    cadical=subprocess.check_output(['lake','env','which','cadical'],cwd=fc,text=True).strip()
    for m in args.masks:
        out=args.output.resolve()/str(m);shared=args.shared_inputs.resolve() if args.shared_inputs else out
        stages=generate(ROOT/f'hard{m}.json.gz',out,cadical,shared)
        if args.check:kernel_check(stages,out,fc,args.workers,shared)

if __name__=='__main__':main()
