#!/usr/bin/env python3
# SPDX-License-Identifier: CERN-OHL-S-2.0
# Copyright 2026 GaWDsSHoW
"""Export the default Community Edition pack using OpenSCAD 2021.01 or newer."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse, shutil, subprocess, json
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"cad/neural_stack.scad"
PRESETS=(100,114,118)
def jobs():
    for p in PRESETS:
        for side in ("left","right"):
            yield f"modules/pitch_{p}_{side}.stl",{"part":side,"pitch_mm":p}
    for q in range(4):
        yield f"base/base_{q}.stl",{"part":"base","quadrant":q}
    yield "base/stack_lock_key.stl",{"part":"key"}
    for part,name in (("couponmale","male_stud"),("couponfemale","female_socket"),("couponkeyleft","seam_left"),("couponkeyright","seam_right"),("key","stack_lock_key")):
        yield f"fit-test/{name}.stl",{"part":part}
    yield "examples/pitch_100_node01_left.stl",{"part":"left","pitch_mm":100,"label":"NODE 01"}
def run(job, exe, dest):
    name,params=job
    path=dest/name;path.parent.mkdir(parents=True,exist_ok=True)
    cmd=[exe,"-o",str(path)]
    for k,v in params.items():cmd += ["-D",f"{k}={json.dumps(v)}"]
    cmd.append(str(SOURCE))
    p=subprocess.run(cmd,capture_output=True,text=True)
    if p.returncode or not path.is_file() or path.stat().st_size==0 or "ERROR:" in p.stderr or "WARNING:" in p.stderr:
        raise RuntimeError(f"{name}: {p.stderr}")
    return name
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--output",type=Path,default=ROOT/"stl")
    ap.add_argument("--jobs",type=int,default=2);ap.add_argument("--openscad",default="openscad")
    args=ap.parse_args(); exe=shutil.which(args.openscad)
    if not exe:raise SystemExit("OpenSCAD CLI not found. Install it or set --openscad.")
    with ThreadPoolExecutor(max_workers=max(1,args.jobs)) as pool:
        for name in pool.map(lambda j:run(j,exe,args.output.resolve()),jobs()):print("EXPORTED",name)
if __name__=="__main__":main()
