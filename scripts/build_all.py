#!/usr/bin/env python3
"""Regenerates all 29 static HTML pages inside ../site/."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

for part in ("build_pages_part1.py", "build_pages_part2.py", "build_pages_part3.py", "build_pages_part4.py"):
    script = os.path.join(HERE, part)
    subprocess.run([sys.executable, script], check=True)

print("All 29 pages in site/ rebuilt cleanly.")
