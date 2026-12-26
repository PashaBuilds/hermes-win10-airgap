"""Check the staged markitdown add-on inside a payload (any OS; needs `pefile`).

    python3 tests/check_markitdown.py <...\\resources\\agent-payload>

Fails when a DLL that a wheel imports is neither shipped nor part of Windows 10 or the payload's
Python. A CI runner has the Visual C++ runtime installed and would hide such a gap; a company PC
may not have it. Also checks that no telemetry-carrying onnxruntime slipped in and that every
executable is win-x64.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pefile

# Part of every Windows 10 x64 installation.
WINDOWS = {"advapi32.dll", "bcrypt.dll", "bcryptprimitives.dll", "crypt32.dll", "gdi32.dll", "kernel32.dll",
           "msvcrt.dll", "ntdll.dll", "ole32.dll", "oleaut32.dll", "psapi.dll", "shell32.dll", "user32.dll",
           "ws2_32.dll"}


def main() -> int:
    payload = Path(sys.argv[1])
    home = payload / "extras" / "markitdown"
    python = next((payload / "tools").glob("python-*"))
    shipped = {p.name.lower() for p in home.rglob("*.dll")} | {p.name.lower() for p in python.glob("*.dll")}
    problems, binaries = [], [p for p in home.rglob("*") if p.suffix.lower() in {".pyd", ".dll", ".exe"}]
    if not binaries:
        problems.append(f"no binaries under {home}; wrong folder?")
    for path in binaries:
        image = pefile.PE(str(path), fast_load=True)
        if image.FILE_HEADER.Machine != 0x8664:
            problems.append(f"{path.name} is not win-x64")
        image.parse_data_directories([1, 13])
        for table in ("DIRECTORY_ENTRY_IMPORT", "DIRECTORY_ENTRY_DELAY_IMPORT"):
            for entry in getattr(image, table, []):
                name = entry.dll.decode().lower()
                if not name.startswith("api-ms-win-") and name not in WINDOWS | shipped:
                    problems.append(f"{path.relative_to(home)} needs {name}, which is not shipped")
        image.close()
    for name in ("onnxruntime", "magika"):
        if (home / "lib" / name).exists():
            problems.append(f"{name} is present in lib")
    for name in ("cli.py", "compat/magika.py", "THIRD-PARTY.txt"):
        if not (home / name).is_file():
            problems.append(f"missing {name}")
    for problem in problems:
        print("PROBLEM:", problem)
    print(f"{len(binaries)} binaries checked:", "REVIEW NEEDED" if problems else "OK")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
