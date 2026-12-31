#!/usr/bin/env python3
# SPDX-License-Identifier: CERN-OHL-S-2.0
# Copyright 2026 GaWDsSHoW
"""Sampled static interference screening at three stock mating interfaces."""
import argparse, shutil, subprocess, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ap=argparse.ArgumentParser();ap.add_argument("--openscad",default="openscad");args=ap.parse_args()
exe=shutil.which(args.openscad)
if not exe:raise SystemExit("OpenSCAD CLI not found")
with tempfile.TemporaryDirectory() as temp:
    for check in ("tier","base","key"):
        file=Path(temp)/(check+".stl")
        r=subprocess.run([exe,"-o",str(file),"-D",'part="none"',"-D",f'check="{check}"',str(ROOT/"cad/qa_interference.scad")],capture_output=True,text=True)
        log=r.stderr+r.stdout
        # OpenSCAD can return nonzero when the desired result is an empty object.
        if "Current top level object is empty" not in log or "ERROR:" in log or (file.exists() and file.stat().st_size>0):
            raise SystemExit(f"FAIL {check}: {log}")
        print(f"PASS {check}: no solid intersection at sampled pose")
