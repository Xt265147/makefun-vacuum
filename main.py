"""Wordless standoff: robot vacuum vs one stubborn sock, high noon on the rug."""
import shutil
from pathlib import Path

src = Path(__file__).resolve().parent / "entry.png"
out = Path("/output/entry.png")
out.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, out)
