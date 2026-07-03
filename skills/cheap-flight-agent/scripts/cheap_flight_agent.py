from __future__ import annotations

import runpy
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
ROOT_MODULE = REPO_ROOT / "cheap_flight_agent.py"


if __name__ == "__main__":
    sys.path.insert(0, str(REPO_ROOT))
    runpy.run_path(str(ROOT_MODULE.resolve()), run_name="__main__")
