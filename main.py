#!/usr/bin/env python3
"""news-image-20261203 entrypoint: copy the pre-rendered front page to the output.

Standard library only, so it runs in the scorer's python:3.13-slim image,
which has no third-party packages installed.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
src = os.path.join(HERE, "entry.png")
dst = os.path.join(OUT, "entry.png")
shutil.copyfile(src, dst)
with open(dst, "rb") as fh:
    head = fh.read(8)
assert head == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
print("wrote", dst, os.path.getsize(dst), "bytes")
