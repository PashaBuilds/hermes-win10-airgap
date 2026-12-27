"""Add the offline markitdown tool and its Hermes skill to a packaged Desktop payload.

    python stage_markitdown.py <...\\app\\resources\\agent-payload> [--report result.json]
    python stage_markitdown.py --relock 3.14

Runs on the factory PC (internet), after the official packaging and before the manifest is
hashed, so app-manifest.tsv, the installer's SHA256 check and rollback cover these files too.

Which markitdown: the newest stable tag (vX.Y.Z; v0.1.8b1 and the like are pre-releases) of
Microsoft's git repository, built from that tag's source. It is accepted only when, inside this
payload, every DLL it needs is present, `markitdown --self-test` passes and markitdown's own tests
pass. Otherwise it is removed again and the version in extras/markitdown/markitdown-version.json is
staged, which must pass the same tests; if that fails too, the build stops. So a bundle always has
the tool, and a broken upstream version cannot block a Hermes release. A newer version that passed
is written back to markitdown-version.json and requirements-win32-x64.txt.

Upstream files are not changed; this only adds:

  extras\\markitdown\\            cli.py, compat\\, lib\\ (markitdown + hash-pinned wheels), THIRD-PARTY.txt
  bin\\markitdown.exe            launcher made like upstream's hermes.exe (pip's distlib stub)
  hermes-agent\\skills\\productivity\\markitdown\\SKILL.md
                                Hermes' own skill sync copies it to HERMES_HOME\\skills on the
                                next start and keeps a user's skill of the same name.

Works on any OS (the wheels are chosen for win_amd64), but the tests that start the payload's
programs run on Windows only; elsewhere nothing is written back.
"""
from __future__ import annotations

import argparse
import email
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile
from pathlib import Path

REPO = "https://github.com/microsoft/markitdown.git"
SOURCE = Path(__file__).resolve().parents[1] / "extras" / "markitdown"
PIN = SOURCE / "markitdown-version.json"
LOCK = SOURCE / "requirements-win32-x64.txt"
SKILL = Path("hermes-agent/skills/productivity/markitdown")
# Neither may be shipped; see docs/09-markitdown.md.
FORBIDDEN = ("onnxruntime", "magika")
# Resolved but not written to the lock: markitdown comes from git, the rest is only needed by magika.
NOT_LOCKED = ("markitdown", "magika", "onnxruntime", "flatbuffers", "protobuf", "click")
# markitdown's own tests, without cloud services, speech and web addresses (not shipped).
UPSTREAM_TESTS = [
    "tests", *(f"--ignore=tests/{name}.py" for name in
               ("test_cu", "test_docintel", "test_docintel_converter", "test_cli_vectors")),
    "-k", "not remote and not speech and not cu_file_types and not http and not input_as_url"]


def say(text: str) -> None:
    print(f"[markitdown] {text}", flush=True)


def git(*argv: str) -> str:
    return subprocess.run(["git", *argv], check=True, stdout=subprocess.PIPE, text=True).stdout


def pip(*argv: str) -> None:
    subprocess.run([sys.executable, "-m", "pip", "--disable-pip-version-check", "--no-input", *argv], check=True)


def version_key(tag: str) -> tuple[int, ...]:
    return tuple(map(int, tag[1:].split(".")))


def newest_stable(listing: str) -> dict:
    """{'tag', 'commit'} of the highest vX.Y.Z in `git ls-remote --tags` output."""
    found: dict[str, str] = {}
    for commit, tag, peeled in re.findall(r"^([0-9a-f]{40})\trefs/tags/(v\d+\.\d+\.\d+)(\^\{\})?$", listing, re.M):
        if peeled or tag not in found:  # an annotated tag's ^{} line names the commit
            found[tag] = commit
    if not found:
        raise SystemExit("no stable markitdown tag found")
    tag = max(found, key=version_key)
    return {"tag": tag, "commit": found[tag]}


def look_up_newest() -> dict:
    for wait in (5, 20, None):
        try:
            return newest_stable(git("ls-remote", "--tags", REPO))
        except subprocess.CalledProcessError:
            if wait is None:
                raise
            time.sleep(wait)
    raise AssertionError


def build_wheel(version: dict, work: Path) -> Path:
    """Clone the tag, check that it is still the expected commit and build its wheel."""
    source = work / "src"
    git("-c", "advice.detachedHead=false", "clone", "--quiet", "--depth", "1", "--branch", version["tag"], REPO, str(source))
    head = git("-C", str(source), "rev-parse", "HEAD").strip()
    if head != version["commit"]:
        raise SystemExit(f"tag {version['tag']} is commit {head}, expected {version['commit']}")
    pip("wheel", "--quiet", "--no-deps", "--wheel-dir", str(work / "wheel"), str(source / "packages" / "markitdown"))
    wheel = work / "wheel" / f"markitdown-{version['tag'][1:]}-py3-none-any.whl"
    if not wheel.is_file():
        raise SystemExit(f"the source of {version['tag']} built {[p.name for p in wheel.parent.iterdir()]}")
    return wheel


def lock_dependencies(uv: str, wheel: Path, minor: str, target: Path) -> None:
    """Write the hash-pinned packages this markitdown needs; versions in LOCK are kept where they still fit."""
    wanted = [line for line in (SOURCE / "requirements.in").read_text(encoding="utf-8").splitlines()
              if line and not line.startswith("#")]
    request = target.with_suffix(".in")
    request.write_text("".join(f"{line} @ {wheel.as_uri()}\n" for line in wanted), encoding="utf-8")
    shutil.copy2(LOCK, target)
    subprocess.run(
        [uv, "pip", "compile", "--quiet", str(request), "--python", sys.executable, "--python-version", minor,
         "--python-platform", "x86_64-pc-windows-msvc", "--only-binary", ":all:", "--generate-hashes",
         "--no-annotate", "--custom-compile-command", f"python helpers/stage_markitdown.py --relock {minor}",
         *(part for name in NOT_LOCKED for part in ("--no-emit-package", name)), "--output-file", str(target)],
        check=True, stdout=subprocess.DEVNULL)


def payload_python(payload: Path) -> tuple[str, str]:
    """(payload-relative python.exe, '3.14') from the payload's own manifest."""
    relative = json.loads((payload / "manifest.json").read_text(encoding="utf-8-sig"))["runtime"]["storePython"]
    match = re.search(r"/python-(3\.\d+)\.", "/" + relative)
    if not match or not (payload / relative).is_file():
        raise SystemExit(f"cannot read the payload's Python from manifest.json: {relative!r}")
    return relative, match[1]


def install_wheels(lib: Path, wheel: Path, lock: Path, minor: str) -> None:
    abi = "cp" + minor.replace(".", "")
    common = ["install", "--quiet", "--target", str(lib), "--no-deps", "--no-compile", "--only-binary", ":all:",
              "--platform", "win_amd64", "--implementation", "cp", "--python-version", minor,
              "--abi", abi, "--abi", "abi3", "--abi", "none"]
    pip(*common, "--require-hashes", "-r", str(lock))
    pip(*common, "--no-index", "--find-links", str(wheel.parent), f"markitdown=={wheel.name.split('-')[1]}")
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


def stage(payload: Path, python: str, minor: str, wheel: Path, lock: Path) -> None:
    home = payload / "extras" / "markitdown"
    lib = home / "lib"
    lib.mkdir(parents=True)
    install_wheels(lib, wheel, lock, minor)
    shutil.copy2(SOURCE / "cli.py", home / "cli.py")
    (home / "compat").mkdir()
    shutil.copy2(SOURCE / "compat" / "magika.py", home / "compat" / "magika.py")
    (home / "THIRD-PARTY.txt").write_text(third_party(lib), encoding="utf-8")
    shutil.copytree(SOURCE / "skill", payload / SKILL)
    write_launcher(payload, python)
    files = [p for p in home.rglob("*") if p.is_file()]
    size = sum(p.stat().st_size for p in files) / 1048576
    say(f"staged for Python {minor}: {len(files)} files, {size:.1f} MB unpacked")


def unstage(payload: Path) -> None:
    shutil.rmtree(payload / "extras" / "markitdown", ignore_errors=True)
    shutil.rmtree(payload / SKILL, ignore_errors=True)
    (payload / "bin" / "markitdown.exe").unlink(missing_ok=True)


def verify(payload: Path, python: str, source: Path, tools: Path) -> None:
    """Raise unless the staged tool works with this payload's own Python and DLLs."""
    sys.path[:0] = [str(tools), str(Path(__file__).resolve().parent)]
    from check_markitdown import check

    problems, count = check(payload)
    if problems:
        raise SystemExit("; ".join(problems))
    say(f"{count} binaries: x64, every DLL present")
    if os.name != "nt":
        say("not Windows: the self-test and markitdown's own tests were NOT run")
        return
    home = payload / "extras" / "markitdown"
    clean = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "PYTHONHOME")}
    # Neither run may leave bytecode in what gets shipped or in the build account's profile.
    clean |= {"PYTHONDONTWRITEBYTECODE": "1", "LOCALAPPDATA": str(tools.parent)}
    subprocess.run([str(payload / "bin" / "markitdown.exe"), "--self-test"], check=True, env=clean)
    paths = os.pathsep.join(map(str, (home / "compat", home / "lib", tools)))
    result = subprocess.run(
        [str(payload / python), "-m", "pytest", "-q", "-p", "no:cacheprovider", *UPSTREAM_TESTS, "-rf", "--tb=line"],
        cwd=source / "packages" / "markitdown", env=clean | {"PYTHONPATH": paths, "PYTHONUTF8": "1"},
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", timeout=1800)
    lines = result.stdout.strip().splitlines()
    print("\n".join(lines[-(25 if result.returncode else 1):]), flush=True)
    if result.returncode:
        raise SystemExit(f"markitdown's own tests failed: {lines[-1] if lines else 'no output'}")


def try_version(version: dict, payload: Path, python: str, minor: str, uv: str, tools: Path, work: Path) -> Path:
    """Stage and test one version; returns the lock it was staged with."""
    work.mkdir()
    wheel = build_wheel(version, work)
    lock = LOCK
    if version != json.loads(PIN.read_text(encoding="utf-8")):
        lock = work / LOCK.name
        lock_dependencies(uv, wheel, minor, lock)
    elif f"--relock {minor}\n" not in LOCK.read_text(encoding="utf-8"):
        raise SystemExit(f"the payload runs Python {minor} but {LOCK.name} was made for another version; "
                         f"run stage_markitdown.py --relock {minor}")
    stage(payload, python, minor, wheel, lock)
    verify(payload, python, work / "src", tools)
    return lock


def adopt(version: dict, lock: Path) -> None:
    if lock != LOCK:
        shutil.copy2(lock, LOCK)
        PIN.write_text(json.dumps(version) + "\n", encoding="utf-8", newline="\n")


def add_to(payload: Path, report: Path | None, work: Path) -> None:
    python, minor = payload_python(payload)
    for path in (payload / "extras" / "markitdown", payload / SKILL, payload / "bin" / "markitdown.exe"):
        if path.exists():
            raise SystemExit(f"{path} already exists; upstream may ship it now. Review before replacing it")
    uv = str(next(payload.glob("tools/uv-*/uv.exe"))) if os.name == "nt" else "uv"
    tools = work / "tools"
    pip("install", "--quiet", "--target", str(tools), "--no-deps", "--require-hashes", "-r", str(SOURCE / "test-tools.txt"))
    pinned = json.loads(PIN.read_text(encoding="utf-8"))
    skipped = ""
    try:
        newest = look_up_newest()
        known = newest["tag"][1:]
    except Exception as exc:
        newest, known, skipped = pinned, "", f"the newest version could not be looked up ({type(exc).__name__})"
    say(f"newest stable: {known or 'unknown'}; last version that passed the tests: {pinned['tag'][1:]}")
    candidates = [newest, pinned] if version_key(newest["tag"]) > version_key(pinned["tag"]) else [pinned]
    for number, version in enumerate(candidates):
        say(f"trying {version['tag']} ({version['commit']})")
        try:
            lock = try_version(version, payload, python, minor, uv, tools, work / str(number))
            break
        except (Exception, SystemExit) as exc:
            unstage(payload)
            if version is candidates[-1]:
                raise
            skipped = f"{version['tag']} did not pass: {exc}"
            print(f"::warning title=markitdown::{skipped}".replace("\n", " "), flush=True)
    if os.name == "nt":
        adopt(version, lock)
    say(f"{version['tag']} is in the bundle")
    if report:
        report.write_text(json.dumps({"version": version["tag"][1:], "commit": version["commit"],
                                      "newestStable": known, "skipped": skipped}), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("payload", type=Path, nargs="?")
    parser.add_argument("--report", type=Path, help="write the staged version to this JSON file")
    parser.add_argument("--relock", metavar="3.14", help="only write the pin and the lock for the newest version")
    args = parser.parse_args()
    if bool(args.payload) == bool(args.relock):
        parser.error("give either a payload or --relock")
    sys.stdout.reconfigure(errors="replace")  # test output may hold characters the console cannot show
    with tempfile.TemporaryDirectory(prefix="md-", ignore_cleanup_errors=True) as temp:
        work = Path(temp)
        if args.relock:
            version, lock = look_up_newest(), work / LOCK.name
            lock_dependencies("uv", build_wheel(version, work), args.relock, lock)
            adopt(version, lock)
            say(f"locked {version['tag']} for Python {args.relock}")
        else:
            add_to(args.payload.resolve(strict=True), args.report, work)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
