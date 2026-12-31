"""From an unzipped copy run python -B Erdos827Review28.py. See Erdos827Review28.md."""
from pathlib import Path
import re
import sys
import subprocess

here = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError('Enable assertions')
def run(name,second=False):
    argv=[sys.executable,'-B','Erdos827'+name+'.py']
    return subprocess.check_output(argv+(['--second'] if second else []),cwd=here)

def normalized(data):
    # The order in which Counter prints entries with the same count is immaterial.
    return re.sub(rb"Counter\(\{([^\n]+?)\}\)",lambda s:
                  b"|".join(sorted(re.findall(rb"(?:\([0-9]+, [0-9]+\)|'[^']+'): [0-9]+",s[1]))),data)
def verify(name,data):
    expected=(here/('Erdos827'+name+'.txt')).read_bytes()
    if data!=expected and not (name=='HLocal' and normalized(data)==normalized(expected)):
        raise ValueError((name,data[-800:],expected[-800:]))
    print(name,'OK',flush=True)
if '--new-only' not in sys.argv:
    subprocess.run([sys.executable,'-B','Erdos827RealReview.py'],cwd=here,check=True)
for name in ('AxisTest','DoubleReflection'):
    verify(name,run(name))
for name in ('ZeroEdges','SingleFlip','TwoPairs','TwoPairsFinish'):
    verify(name,run(name)+run(name,True))
verify('HLocal',b''.join(run(name,flag) for name in ('FourSigns','ParallelogramOff') for flag in (False,True)))
print('28-pair review complete. OrdinaryChord is a separate optional check. No Lean verification.')
