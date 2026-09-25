"""Run Ren'Py lint and all tests in an isolated copy, preserving player saves."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
runs = root / "art_refresh" / "test-runs"
runs.mkdir(parents=True, exist_ok=True)
stage = Path(tempfile.mkdtemp(prefix="check-", dir=runs))
for source in (root / "game").rglob("*"):
    relative = source.relative_to(root / "game")
    if not source.is_file() or relative.parts[0] in {"saves", "cache"}:
        continue
    if source.suffix in {".rpyc", ".rpyb", ".rpa"}:
        continue
    target = stage / "game" / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    if source.suffix == ".rpy":
        shutil.copy2(source, target)
    else:
        try:
            os.link(source, target)
        except OSError:
            shutil.copy2(source, target)

environment = os.environ.copy()
environment["RENPY_PATH_TO_SAVES"] = str(stage / "user-saves")
engine = root.parent / "renpy.py"
failed = False
for command, args in (("lint", []), ("test", ["--report-detailed", "--overwrite-screenshots"])):
    result = subprocess.run([sys.executable, str(engine), str(stage), command, *args],
                            env=environment, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    report = root / "art_refresh" / ("lint.txt" if command == "lint" else "test-results.txt")
    report.write_bytes(result.stdout)
    tail = result.stdout.decode("utf-8-sig", errors="replace").splitlines()[-13:]
    print("\n".join(tail))
    failed |= result.returncode != 0 or b"Full traceback:" in result.stdout

for name in ("art_refresh", "migration"):
    screenshots = stage / name / "screenshots"
    if screenshots.exists():
        shutil.copytree(screenshots, root / "art_refresh" / "screenshots", dirs_exist_ok=True)

print(f"Isolated test project: {stage}")
sys.exit(1 if failed else 0)
