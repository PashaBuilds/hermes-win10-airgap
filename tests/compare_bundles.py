"""Check that a repackaged bundle differs from the published one only by the markitdown add-on.

    python3 tests/compare_bundles.py <published bundle folder> <new bundle folder>

Reads the two app-manifest.tsv files (SHA256, size, path of every app file). Prints one JSON line
with the counts; exits 1 when any other file was added, removed or changed.
"""
import json
import sys
from pathlib import Path

AGENT = "resources\\agent-payload\\"
ADDED = (AGENT + "extras\\markitdown\\", AGENT + "bin\\markitdown.exe",
         AGENT + "hermes-agent\\skills\\productivity\\markitdown\\")


def manifest(folder: str) -> dict[str, tuple[str, str]]:
    lines = (Path(folder) / "app-manifest.tsv").read_text(encoding="utf-8").splitlines()
    return {path: (sha, size) for sha, size, path in (line.split("\t") for line in lines)}


old, new = manifest(sys.argv[1]), manifest(sys.argv[2])
hermes_old, hermes_new = ({p: v for p, v in m.items() if not p.startswith(ADDED)} for m in (old, new))
wrong = sorted(p for p in hermes_old.keys() | hermes_new.keys() if hermes_old.get(p) != hermes_new.get(p))
for path in wrong[:50]:
    print("DIFFERENT:", path, hermes_old.get(path), hermes_new.get(path))
if len(new) == len(hermes_new):
    wrong.append("no markitdown files")
    print("DIFFERENT: the new bundle has no markitdown files")
print(json.dumps({"identical": len(hermes_new) if not wrong else 0, "added": len(new) - len(hermes_new), "total": len(new)}))
sys.exit(1 if wrong else 0)
