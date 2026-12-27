import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "skills" / "wj-optimize-docs" / "scripts" / "list_docs.py"


def test_named_missing_file(tmp_path: Path):
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(tmp_path), "--files", "missing.md"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 2
    assert "missing files" in result.stderr


def test_project_inventory(tmp_path: Path):
    (tmp_path / "README.md").write_text("# Hello\n", encoding="utf-8")
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "guide.md").write_text("# Guide\n", encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(tmp_path)],
        capture_output=True,
        text=True,
        check=True,
    )
    data = json.loads(result.stdout)
    paths = [item["path"] for item in data["docs"]]
    assert "README.md" in paths
    assert "docs/guide.md" in paths
