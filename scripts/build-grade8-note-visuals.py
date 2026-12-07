"""Compatibility entry point; notes now cover all JSS grades."""
import runpy
from pathlib import Path
runpy.run_path(str(Path(__file__).with_name("build-jss-note-visuals.py")), run_name="__main__")
