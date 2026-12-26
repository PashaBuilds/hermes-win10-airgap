"""Add the offline markitdown tool and its Hermes skill to a packaged Desktop payload.

    python stage_markitdown.py <...\\app\\resources\\agent-payload>

Runs on the factory PC (internet), after the official packaging and before the manifest is
hashed, so app-manifest.tsv, the installer's SHA256 check and rollback cover these files too.
Upstream files are not changed; this only adds:

  extras\\markitdown\\            cli.py, compat\\, lib\\ (hash-pinned wheels), THIRD-PARTY.txt
  bin\\markitdown.exe            launcher made like upstream's hermes.exe (pip's distlib stub)
  hermes-agent\\skills\\productivity\\markitdown\\SKILL.md
                                Hermes' own skill sync copies it to HERMES_HOME\\skills on the
                                next start and keeps a user's skill of the same name.

Works on any OS (the wheels are chosen for win_amd64), which lets the tests inspect the result.
"""
from __future__ import annotations

import argparse
import email
import io
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "extras" / "markitdown"
SKILL = Path("hermes-agent/skills/productivity/markitdown")
# DLLs a clean Windows 10 or the payload's own Python folder provides. Anything else a wheel
# needs must be inside the wheel; see docs/09-markitdown.md (onnxruntime was left out for this reason).
FORBIDDEN = ("onnxruntime", "magika")


def payload_python(payload: Path) -> tuple[str, str]:
    """(payload-relative python.exe, '3.14') from the payload's own manifest."""
    relative = json.loads((payload / "manifest.json").read_text(encoding="utf-8-sig"))["runtime"]["storePython"]
    match = re.search(r"/python-(3\.\d+)\.", "/" + relative)
    if not match or not (payload / relative).is_file():
        raise SystemExit(f"cannot read the payload's Python from manifest.json: {relative!r}")
    return relative, match[1]


def install_wheels(lib: Path, minor: str) -> None:
    pinned = (SOURCE / "requirements-win32-x64.txt").read_text(encoding="utf-8")
    if f"--python-version {minor} " not in pinned:
        raise SystemExit(
            f"the payload runs Python {minor} but extras/markitdown/requirements-win32-x64.txt was "
            "resolved for another version; regenerate it (see requirements.in)")
    abi = "cp" + minor.replace(".", "")
    subprocess.run(
        [sys.executable, "-m", "pip", "install", "--disable-pip-version-check", "--no-input", "--quiet",
         "--target", str(lib), "--no-deps", "--no-compile", "--require-hashes", "--only-binary", ":all:",
         "--platform", "win_amd64", "--implementation", "cp", "--python-version", minor,
         "--abi", abi, "--abi", "abi3", "--abi", "none",
         "-r", str(SOURCE / "requirements-win32-x64.txt")], check=True)
    # pip writes console launchers that name this machine's interpreter; nothing uses them.
    shutil.rmtree(lib / "bin", ignore_errors=True)
    shutil.rmtree(lib / "Scripts", ignore_errors=True)
    for name in ("numpy", "pandas"):  # 1600 unit-test files that nothing imports
        for tests in [p for p in (lib / name).rglob("tests") if p.is_dir()]:
            shutil.rmtree(tests, ignore_errors=True)
    for name in FORBIDDEN:
        if (lib / name).exists():
            raise SystemExit(f"{name} must not be shipped (see docs/09-markitdown.md)")


def third_party(lib: Path) -> str:
    rows = []
    for info in sorted(lib.glob("*.dist-info"), key=lambda p: p.name.lower()):
        meta = email.message_from_string((info / "METADATA").read_text(encoding="utf-8"))
        named = [c.split("::")[-1].strip() for c in meta.get_all("Classifier", []) if c.startswith("License ::")]
        text = meta.get("License-Expression") or ", ".join(named) or (meta.get("License") or "").splitlines()[0:1]
        if not text:
            raise SystemExit(f"no licence in the metadata of {info.name}")
        rows.append(f"{meta['Name']} {meta['Version']}: {text if isinstance(text, str) else text[0]}")
    return ("Python packages in lib\\ and their licences, from each package's own metadata.\n"
            "Full licence texts are in lib\\<package>.dist-info.\n\n" + "\n".join(rows) + "\n")


def write_launcher(payload: Path, python: str) -> Path:
    stub = payload / Path(python).parent / "Lib/site-packages/pip/_vendor/distlib/t64.exe"
    if not stub.is_file():
        raise SystemExit(f"distlib launcher stub missing from the payload's Python: {stub}")
    body = io.BytesIO()
    with zipfile.ZipFile(body, "w") as archive:  # fixed date: same input, same bytes
        archive.writestr(zipfile.ZipInfo("__main__.py", (2020, 1, 1, 0, 0, 0)),
                         (SOURCE / "launcher_main.py").read_bytes())
    # Same relocatable form as upstream's hermes.exe: the stub replaces <launcher_dir> at run time.
    shebang = "#!<launcher_dir>\\..\\" + python.replace("/", "\\") + "\n"
    target = payload / "bin" / "markitdown.exe"
    if target.exists():
        raise SystemExit(f"upstream now ships {target}; review before replacing it")
    target.write_bytes(stub.read_bytes() + shebang.encode("ascii") + body.getvalue())
    return target


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("payload", type=Path)
    payload = parser.parse_args().payload.resolve(strict=True)
    python, minor = payload_python(payload)
    home, skill = payload / "extras" / "markitdown", payload / SKILL
    for path in (home, skill):
        if path.exists():
            raise SystemExit(f"{path} already exists; upstream may ship it now. Review before replacing it")
    lib = home / "lib"
    lib.mkdir(parents=True)
    install_wheels(lib, minor)
    shutil.copy2(SOURCE / "cli.py", home / "cli.py")
    (home / "compat").mkdir()
    shutil.copy2(SOURCE / "compat" / "magika.py", home / "compat" / "magika.py")
    (home / "THIRD-PARTY.txt").write_text(third_party(lib), encoding="utf-8")
    shutil.copytree(SOURCE / "skill", skill)
    write_launcher(payload, python)
    files = [p for p in home.rglob("*") if p.is_file()]
    size = sum(p.stat().st_size for p in files) / 1048576
    print(f"[H4.9] markitdown staged for Python {minor}: {len(files)} files, {size:.1f} MB unpacked", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
