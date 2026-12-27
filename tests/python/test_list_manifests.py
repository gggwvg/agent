import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "skills" / "wj-update-deps" / "scripts" / "list_manifests.py"


def test_missing_dir(tmp_path: Path):
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(tmp_path), "--dir", "missing"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 2
    assert "directory not found" in result.stderr


def test_detects_go_and_node(tmp_path: Path):
    (tmp_path / "go.mod").write_text("module example.com/app\n", encoding="utf-8")
    (tmp_path / "package.json").write_text('{"name":"app"}\n', encoding="utf-8")
    (tmp_path / "package-lock.json").write_text("{}\n", encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(tmp_path)],
        capture_output=True,
        text=True,
        check=True,
    )
    data = json.loads(result.stdout)
    paths = [item["path"] for item in data["manifests"]]
    assert "go.mod" in paths
    assert "package.json" in paths
    node = next(item for item in data["manifests"] if item["path"] == "package.json")
    assert node["package_manager"] == "npm"


def test_detects_swift_and_skips_derived_data(tmp_path: Path):
    (tmp_path / "Package.swift").write_text("// swift-tools-version: 6.0\n", encoding="utf-8")
    (tmp_path / "Package.resolved").write_text("{}\n", encoding="utf-8")
    xcode = (
        tmp_path
        / "App.xcodeproj"
        / "project.xcworkspace"
        / "xcshareddata"
        / "swiftpm"
    )
    xcode.mkdir(parents=True)
    (xcode / "Package.resolved").write_text("{}\n", encoding="utf-8")
    derived = tmp_path / "DerivedData-ios" / "SourcePackages" / "checkouts" / "GRDB"
    derived.mkdir(parents=True)
    (derived / "Package.swift").write_text("// swift-tools-version: 6.0\n", encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(tmp_path)],
        capture_output=True,
        text=True,
        check=True,
    )
    data = json.loads(result.stdout)
    paths = [item["path"] for item in data["manifests"]]
    assert "Package.swift" in paths
    assert "App.xcodeproj/project.xcworkspace/xcshareddata/swiftpm/Package.resolved" in paths
    assert all(not path.startswith("DerivedData") for path in paths)
    swift = next(item for item in data["manifests"] if item["path"] == "Package.swift")
    assert swift["ecosystem"] == "swift"
    assert "Package.resolved" in swift["lockfiles"]
