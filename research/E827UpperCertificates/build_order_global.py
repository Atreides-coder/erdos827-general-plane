"""Recreate and kernel-check the 342-chamber certificate in a clean build directory.

Requires Python 3.10+ and the built, pinned formal-conjectures checkout.
CaDiCaL emits LRAT hints. Only ordinary natural deduction and kernel-evaluated
finite checks are used by the proof of the reported theorem.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import shutil
import subprocess
import sys

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--formal-conjectures', required=True, type=Path)
    p.add_argument('--output', required=True, type=Path)
    p.add_argument('--jobs', default=1, type=int)
    p.add_argument('--geometry', action='store_true',
                   help='Also compile the unconditional real-parameter chamber reduction.')
    a = p.parse_args()
    if a.jobs < 1:
        p.error('--jobs must be positive')
    repo = a.formal_conjectures.resolve()
    out = a.output.resolve()
    src = out/'sources'
    lib = out/'lean'
    cert = out/'certificate'
    scripts = Path(__file__).resolve().parent
    project = scripts.parent
    for dest in [src, lib, cert]:
        dest.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    lean = Path(subprocess.check_output(['elan','which','lean'],cwd=repo,text=True).strip())
    pinned_path = subprocess.check_output(['lake','env','printenv','LEAN_PATH'],cwd=repo,text=True).strip()
    env['LEAN_PATH'] = str(lib)+os.pathsep+pinned_path
    subprocess.run([sys.executable,str(scripts/'check_order.py'),'--output',str(cert),
                    '--cadical',str(lean.with_name('cadical'))],check=True)
    for generator in ['export_order_global.py','export_order_rup.py']:
        subprocess.run([sys.executable,str(scripts/generator),'--input',str(cert),
                        '--output',str(src)],check=True)
    for file in src.glob('*.lean'):
        if file.read_bytes() != (project/file.name).read_bytes():
            raise RuntimeError('Generated Lean source differs from committed source: '+file.name)
    for module in ['Types','Rules','Block']:
        name='E827UpperOrderGlobal'+module+'.lean'
        shutil.copy2(project/name,src/name)

    prefix='E827UpperOrderGlobal'
    def compile(mod):
        name=prefix+mod
        subprocess.run([str(lean),'-j1','-R',str(src),'-o',str(lib/(name+'.olean')),
                        str(src/(name+'.lean'))],cwd=repo,env=env,check=True)

    for mod in ['Types','Lookup','Rules','Block','SATData','Reasons','RUPTypes','RUPBase']:
        compile(mod)
    with ThreadPoolExecutor(a.jobs) as workers:
        list(workers.map(compile,['RUPD'+str(i) for i in range(21)]))
    for mod in ['Checks','RUP','SAT','']:
        compile(mod)
    if a.geometry:
        compiled = {file.stem for file in lib.glob('*.olean')}
        def geometry_module(mod):
            if mod in compiled:
                return
            reference = project/(mod+'.lean')
            if not reference.is_file():
                return  # an external library module from the pinned checkout
            text = reference.read_text()
            for line in text.splitlines():
                if line.startswith('import '):
                    geometry_module(line.removeprefix('import ').strip())
            path = src/reference.name
            shutil.copy2(reference,path)
            subprocess.run([str(lean),'-j1','-R',str(src),'-o',str(lib/(mod+'.olean')),
                            str(path)],cwd=repo,env=env,check=True)
            compiled.add(mod)
        geometry_module('E827UpperOrderGlobalCounts')
    audit = src/'Audit.lean'
    target = 'E827UpperOrderGlobalCounts' if a.geometry else 'E827UpperOrderGlobal'
    theorem = 'selection_of_ordinary_pattern' if a.geometry else 'hard_of_world'
    audit.write_text(f'import {target}\n\n/-! Audit the ordinary certificate. -/\n'
                     f'#print axioms E827Upper.Ordinary.{theorem}\n')
    subprocess.run([str(lean),str(audit)],cwd=repo,env=env,check=True)

if __name__=='__main__':
    main()
