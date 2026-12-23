"""Created 2026-12-22. The package runs from its own folder, as an install leaves it."""
from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys


PACKAGE = Path(__file__).parents[1] / "src" / "research_evidence"


def test_the_command_starts_with_nothing_but_the_package_folder(tmp_path: Path) -> None:
    """An install holds only the package folder, so no module may need a file beside it."""
    shutil.copytree(PACKAGE, tmp_path / "site" / "research_evidence")
    done = subprocess.run(
        [sys.executable, "-c",
         "import research_evidence, sys; print(research_evidence.__file__); "
         "from research_evidence.cli import main; sys.argv = ['research-evidence', '--help']; main()"],
        capture_output=True, text=True, cwd=tmp_path,
        env=dict(os.environ, PYTHONPATH=str(tmp_path / "site")),
    )
    assert done.returncode == 0, done.stderr
    assert str(tmp_path) in done.stdout.splitlines()[0]
    assert "usage: research-evidence" in done.stdout
