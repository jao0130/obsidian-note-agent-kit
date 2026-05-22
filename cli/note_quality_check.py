"""Backward-compatible wrapper for the note workflow CLI.

Usage:
    python note_quality_check.py Obsidian/OBS/machine-learning
    python note_quality_check.py Obsidian/OBS/ai-tools --require-image
"""

from __future__ import annotations

import sys

from note_workflow_cli import main


if __name__ == "__main__":
    sys.argv.insert(1, "quality")
    main()

