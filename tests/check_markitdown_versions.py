"""Test how the factory picks a markitdown version, with a real payload (Windows, internet).

    python tests/check_markitdown_versions.py <copy of ...\\resources\\agent-payload>

The payload must not contain the add-on yet; it is changed, so pass a throw-away copy. Pins v0.1.9 in
a temporary copy of the factory and checks both outcomes: the newest stable version passes and is
adopted, and a newest version that fails after staging is replaced by the pinned one.
"""
import importlib.util
import json
import shutil
import sys
import tempfile
from pathlib import Path

FACTORY = Path(__file__).resolve().parents[1] / "factory" / "HermesAirgapFactoryAuto_v4"
OLD = {"tag": "v0.1.9", "commit": "21d9c1d01ecc12538dab19811fd247ef2f96ef60"}


def load(folder: Path):
    """stage_markitdown.py from a private copy of the factory whose pin is v0.1.9."""
    shutil.copytree(FACTORY / "extras", folder / "extras")
    shutil.copytree(FACTORY / "helpers", folder / "helpers")
    spec = importlib.util.spec_from_file_location("stage_markitdown", folder / "helpers" / "stage_markitdown.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.PIN.write_text(json.dumps(OLD), encoding="utf-8")
    return module


def staged_version(payload: Path) -> list[str]:
    return [p.name for p in (payload / "extras/markitdown/lib").glob("markitdown-*.dist-info")]


def main() -> int:
    payload = Path(sys.argv[1]).resolve()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as temp:
        work = Path(temp)
        stage = load(work / "f1")
        listing = "\n".join(f"{c * 40}\trefs/tags/{t}" for c, t in (
            ("1", "v0.1.9"), ("2", "v0.1.10"), ("3", "v0.1.10^{}"), ("4", "v0.1.11b1"), ("5", "v0.2.0rc1"), ("6", "nightly")))
        assert stage.newest_stable(listing) == {"tag": "v0.1.10", "commit": "3" * 40}

        print("== newer version passes: used and adopted", flush=True)
        report = work / "report.json"
        (work / "w1").mkdir()
        stage.add_to(payload, report, work / "w1")
        result, pin = json.loads(report.read_text()), json.loads(stage.PIN.read_text())
        print(result)
        assert result["version"] == result["newestStable"] == pin["tag"][1:] and not result["skipped"], pin
        assert stage.version_key(pin["tag"]) > stage.version_key(OLD["tag"])
        assert staged_version(payload) == [f"markitdown-{result['version']}.dist-info"]
        stage.unstage(payload)

        print("== newer version fails its tests: the pinned one is used, nothing is adopted", flush=True)
        stage = load(work / "f2")
        real = stage.verify

        def broken_newest(payload, *rest):
            if staged_version(payload) != ["markitdown-0.1.9.dist-info"]:
                raise SystemExit("simulated failure")
            real(payload, *rest)

        stage.verify = broken_newest
        (work / "w2").mkdir()
        stage.add_to(payload, report, work / "w2")
        result = json.loads(report.read_text())
        print(result)
        assert result["version"] == "0.1.9" and "simulated failure" in result["skipped"]
        assert json.loads(stage.PIN.read_text()) == OLD
        assert staged_version(payload) == ["markitdown-0.1.9.dist-info"]
        stage.unstage(payload)
        assert not (payload / "extras/markitdown").exists() and not (payload / "bin/markitdown.exe").exists()
    print("version selection: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
