"""Process boundary for the read-only H5 certificates, Python 3.13/python-flint.

On macOS _fq_vec_clear faulted during finalize_modules, after computation.
Keep the namespaces alive until the OS releases the whole process.
This is for the three read-only checks below ONLY, with no output files
or shutdown hooks. Any exception including SystemExit is an error.
"""

import os
import sys
import traceback
from pathlib import Path


def run(mode=None):
    if sys.flags.optimize or (mode is None and len(sys.argv) < 2):
        raise SystemExit("enable assertions and supply Limit, Cyclic or Escape")
    args = sys.argv[1:]
    if mode is None:
        mode = args.pop(0)
    if mode not in ("Limit", "Cyclic", "Escape"):
        raise SystemExit("unknown check")
    root = Path(__file__).resolve().parent
    script = root / ("Erdos827H5" + mode + ".py")
    os.chdir(root)
    sys.argv = [str(script)] + args
    namespace = {"__name__": "__main__", "__file__": str(script), "_h5_checked": True}
    status = 1
    try:
        exec(compile(script.read_bytes(), str(script), "exec"), namespace)
        sys.stdout.flush()
        sys.stderr.flush()
        status = 0
    except BaseException:
        traceback.print_exc()
    finally:
        try:
            sys.stdout.flush()
            sys.stderr.flush()
        except BaseException:
            status = 1
        os._exit(status)


if __name__ == "__main__":
    run()
