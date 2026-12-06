"""Build the design boards in design/ as standalone HTML pages.

The board scripts write canvas boards (project/*.dc.html) into the current
directory; this runs them in a scratch directory and turns the result into
plain pages with render.py. The boards are mock-ups, not shipped assets.
"""
import os, runpy, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOARDS = ("chosen", "variants", "main", "ux", "uxmore", "seals4", "site")

sys.path.insert(0, HERE)
with tempfile.TemporaryDirectory() as tmp:
    os.makedirs(os.path.join(tmp, "project"))
    cwd = os.getcwd()
    os.chdir(tmp)
    try:
        for b in BOARDS:
            runpy.run_path(os.path.join(HERE, f"{b}.py"), run_name="__main__")
    finally:
        os.chdir(cwd)
    out = os.path.join(ROOT, "design")
    for f in os.listdir(out) if os.path.isdir(out) else ():
        if f.endswith(".html"):
            os.remove(os.path.join(out, f))
    subprocess.run([sys.executable, os.path.join(HERE, "render.py"), os.path.join(tmp, "project"), out], check=True)
