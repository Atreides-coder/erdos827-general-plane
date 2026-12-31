"""Run the computational checks included in the five-reading review package.
Python 3.10+, python-flint 0.9.0, Singular available on PATH. Does not launch Lean.
"""
import subprocess
import sys
from pathlib import Path

here=Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def run(name,flag=False):
    argv=[sys.executable,'-B','Erdos827'+name+'.py']
    return subprocess.check_output(argv+(['--second'] if flag else []),cwd=here)

def verify(name,data):
    expected=(here/('Erdos827'+name+'.txt')).read_bytes()
    if data != expected:
        raise ValueError((name,data[:120],expected[:120]))
    print(name,'OK',flush=True)

for name in ['SevenLinks','TripleSmooth','SupportMoments','SixReadings','PairedPlanes','ObserverSwap','HeightForest']:
    verify(name,run(name))
for flag,label in [(False,'-first'),(True,'-second')]:
    verify('GenericFive'+label,run('GenericFive',flag))
for name in ['FivePaschAudit','OneEdge']:
    verify(name,run(name)+run(name,True))
print('All included regression outputs agree. This is not a proof of n_5 = 13.')

