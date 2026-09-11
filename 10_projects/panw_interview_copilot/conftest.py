"""Ensures flat imports (e.g. `from engine import InterviewEngine`) work
under pytest despite this directory living under a numbered parent
(10_projects) that isn't a valid dotted package name."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
