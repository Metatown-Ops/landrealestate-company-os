"""Build the public company website. Internal design files stay in the repository."""
from pathlib import Path
import runpy
import sys

sys.dont_write_bytecode = True

root = Path(__file__).resolve().parents[1]
runpy.run_path(str(root / "website" / "build.py"), run_name="__main__")
