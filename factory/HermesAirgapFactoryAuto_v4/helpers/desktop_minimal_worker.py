"""Minimal Windows 10 Desktop payload for an air-gapped intranet (factory v4.7+).

Runs inside the official isolated PM preparation dispatcher (same entry as the
v4.4 Slim worker, through helpers/desktop_prepare_driver.py). It changes only
two SELECTIONS, never source files, hashes or verification:

1. Python extras of the bundled agent venv: core + web + mcp (not all extras).
2. Managed tools staged into the payload: an allowlist instead of every
   non-internal package in pm/lock.json. Chromium is not in upstream's default
   bundle anymore (it is a first-use download). The allowlist still stages it,
   because an air-gapped machine cannot fetch it later. Upstream prunes the
   staged store to this selection (prune_staged_store -> facts.retain) and
   records facts for exactly these tools, so manifest/facts stay consistent.

Excluded on purpose (models are served by company servers; no Internet):
llamacpp-* (local model serving), cua-driver (computer use), gh (GitHub CLI),
bws (Bitwarden secrets), whispercpp/iron-proxy/termux/dmgbuild if present.
optional=True packages are "installed on demand" upstream and their absence
"never blocks PATH activation" (pm/package.py).

v1.0.1 moved the llama.cpp engines into _FIRST_USE_TOOLS as well. They stay
out of this bundle. ensure_engine() downloads one only when a person starts
the local-engine install. installed_engine() never downloads. A chat that
uses a company endpoint does not start that install. Model weights are a
second download. Chromium is different: the browser tool calls pm.ensure
before the first browser job, so Chromium stays in the payload.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

# Keep in sync with BuildHermesDesktopWin10.ps1 ($ToolAllowlist).
# Tools the upstream desktop bundle is still expected to stage itself.
BUNDLED = ("python", "uv", "node", "npm", "ffmpeg", "ripgrep", "git")
# Upstream v1.0.0 (commit e271ab67154c, 2026-12-04, "perf(bundles): leave Chromium
# out of Windows and Linux bundles") moved Chromium into _FIRST_USE_TOOLS. The
# browser then downloads PM's pinned Chrome-for-Testing build on first use
# (browser.launcher._maybe_autoinstall_chromium -> pm.ensure("chromium")).
# An air-gapped machine cannot do that download, so we stage the same package
# back into the payload store. browser_runtime.chromium_executable() finds it
# via pm.installed_package before any download. On Windows v1.0.1 upstream also
# keeps Chromium in the sealed bundle (_SIGNED_ON_WINDOWS) so the signing pass
# can sign it. The allowlist still requires it either way. agent-browser left
# in v0.22.6; browser_exec drives this Chromium directly.
OFFLINE_REINCLUDE = ("chromium",)
# v1.0.1 (perf(bundles): leave llama.cpp engines out of desktop bundles).
# Reviewed and left out. A new _FIRST_USE_TOOLS name must be added here or to
# OFFLINE_REINCLUDE before the factory will build.
REVIEWED_OMIT = (
    "llamacpp-cpu",
    "llamacpp-cuda",
    "llamacpp-hip",
    "llamacpp-metal",
    "llamacpp-vulkan",
)
ALLOWLIST = BUNDLED + OFFLINE_REINCLUDE
# Every upstream first-use name, classified. Equality is the drift check.
EXPECTED_FIRST_USE = frozenset(OFFLINE_REINCLUDE) | frozenset(REVIEWED_OMIT)
# Never allowed to be dropped: required (optional=False) runtime roots on win32.
REQUIRED = ("python", "uv", "node", "npm", "ffmpeg", "ripgrep")
AIRGAP_TARGET = "win32-x64"


def install_overrides(expected_venv: Path) -> tuple[list, list]:
    """Patch the two selections in-process. Returns (extras_used, tools_used) trackers."""
    import pm
    from scripts.bundles import native as native_module

    # ---- 1. Python extras: core + web + mcp
    original_build_environment = pm.build_environment
    extras_used = []

    def scoped_build_environment(*a, **kwargs):
        out = Path(kwargs["out"]).resolve() if "out" in kwargs else None
        if out == expected_venv and kwargs.get("all_extras") is True:
            if extras_used:
                raise RuntimeError("Desktop payload venv was built twice unexpectedly")
            print("[H4.8] Bundled Desktop venv: core + web + mcp (not all extras)", flush=True)
            kwargs = {**kwargs, "extras": ("web", "mcp"), "all_extras": False}
            extras_used.append(True)
        return original_build_environment(*a, **kwargs)

    pm.build_environment = scoped_build_environment

    # ---- 2. Managed tools: allowlist
    original_names = native_module._bundle_package_names
    tools_used = []

    def minimal_bundle_package_names() -> list[str]:
        if not hasattr(native_module, "_FIRST_USE_TOOLS"):
            raise RuntimeError(
                "Upstream no longer exposes _FIRST_USE_TOOLS; the first-use hook moved"
            )
        classified = frozenset(OFFLINE_REINCLUDE) | frozenset(REVIEWED_OMIT)
        overlap = frozenset(OFFLINE_REINCLUDE) & frozenset(REVIEWED_OMIT)
        leaked = [n for n in REVIEWED_OMIT if n in ALLOWLIST]
        if overlap or classified != EXPECTED_FIRST_USE or leaked:
            raise RuntimeError(
                "First-use classification is inconsistent: "
                f"reinclude={list(OFFLINE_REINCLUDE)} omit={list(REVIEWED_OMIT)}"
            )
        first_use = frozenset(native_module._FIRST_USE_TOOLS)
        if first_use != EXPECTED_FIRST_USE:
            raise RuntimeError(
                "Upstream first-use set is "
                f"{sorted(first_use)}; factory reviewed {sorted(EXPECTED_FIRST_USE)}. "
                "Classify each name as OFFLINE_REINCLUDE or REVIEWED_OMIT before building"
            )
        full = list(original_names())
        missing = [n for n in BUNDLED if n not in full]
        if missing:
            raise RuntimeError(
                f"Upstream bundle set no longer offers {missing}; review the factory allowlist"
            )
        from pm.install import _lockfile
        from pm.registry import get_package

        lock_names = set(_lockfile().names())
        chosen = [n for n in full if n in ALLOWLIST]
        for name in OFFLINE_REINCLUDE:
            if name in chosen:
                # Still in the upstream bundle (first-use list and bundle diverged).
                continue
            if name not in lock_names:
                raise RuntimeError(
                    f"Offline tool {name} is no longer a PM package; the airgap bundle cannot vendor it"
                )
            reason = get_package(name).missing_reason(AIRGAP_TARGET)
            if reason is not None:
                raise RuntimeError(
                    f"Offline tool {name} has no {AIRGAP_TARGET} build ({reason})"
                )
            chosen.append(name)
        for name in REQUIRED:
            if name not in chosen:
                raise RuntimeError(f"Required runtime tool {name} would be dropped")
        unknown = [n for n in chosen if n not in ALLOWLIST]
        if unknown:
            raise RuntimeError(f"Selection escaped the allowlist: {unknown}")
        dropped = [n for n in full if n not in ALLOWLIST]
        print(f"[H4.8] Desktop payload tools : {', '.join(chosen)}", flush=True)
        print(f"[H4.8] Excluded (not needed) : {', '.join(dropped) or '-'}", flush=True)
        if set(chosen) != set(ALLOWLIST):
            raise RuntimeError(f"Selection {chosen} does not match allowlist {list(ALLOWLIST)}")
        print(
            "[H4.8] Offline reinclude     : "
            + (", ".join(n for n in OFFLINE_REINCLUDE if n in chosen) or "-")
            + " (staged so first use does not download)",
            flush=True,
        )
        print(
            "[H4.8] Reviewed omit         : "
            + ", ".join(REVIEWED_OMIT)
            + " (first-use only on a deliberate local-engine install; not shipped)",
            flush=True,
        )
        tools_used.append(chosen)
        return chosen

    native_module._bundle_package_names = minimal_bundle_package_names

    return extras_used, tools_used


def main() -> None:
    args = sys.argv[1:]
    if "--request" not in args or "--worker" not in args:
        raise ValueError("Worker may only be invoked through official desktop preparation")
    idx = args.index("--request")
    if idx + 1 >= len(args):
        raise ValueError("Missing official desktop request.json")
    request_path = Path(args[idx + 1]).resolve(strict=True)
    request = json.loads(request_path.read_text(encoding="utf-8-sig"))
    source = Path(request["source"]).resolve(strict=True)
    if request.get("variant") != "bundled":
        raise ValueError("Minimal worker only supports the bundled variant")
    expected_venv = (source / "apps/desktop/build/agent-payload/venv").resolve()
    sys.path.insert(0, str(source))

    extras_used, tools_used = install_overrides(expected_venv)
    from scripts.bundles.desktop_prepare import main as official_main
    official_main()
    if not extras_used:
        raise RuntimeError("web+mcp selection was not used; refusing to claim a minimal Desktop prepare")
    if not tools_used:
        raise RuntimeError("Tool allowlist was not used; refusing to claim a minimal Desktop prepare")


if __name__ == "__main__":
    main()
