"""Make the small standalone tutor modules importable under pytest."""

import sys
from pathlib import Path


sys.path.insert(0, str(Path(__file__).parent))
