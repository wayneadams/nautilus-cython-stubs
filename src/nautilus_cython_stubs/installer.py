"""Install/uninstall logic for NautilusTrader Cython stubs.

The stubs cannot be distributed as a standalone PEP 561 stub-only package
because nautilus_trader is a hybrid Python/Cython package — type checkers
that find a `nautilus_trader-stubs` package treat it as the source of truth
and stop seeing the pure-Python `.py` modules in the original package.

The workaround is to copy the .pyi files directly into the installed
nautilus_trader package directory, so they sit alongside the compiled .pyd/.so
files. This is what this installer does.
"""

from __future__ import annotations

import importlib.util
import shutil
from dataclasses import dataclass
from pathlib import Path

# Marker file written into the target package on install — used to detect
# previously installed stubs and to drive a clean uninstall.
MANIFEST_FILE = ".nautilus_cython_stubs_manifest"


@dataclass
class InstallResult:
    target_dir: Path
    files_copied: int
    files_skipped: int


@dataclass
class UninstallResult:
    target_dir: Path
    files_removed: int


def find_nautilus_trader() -> Path:
    """Locate the installed `nautilus_trader` package directory."""
    spec = importlib.util.find_spec("nautilus_trader")
    if spec is None or spec.origin is None:
        raise RuntimeError(
            "nautilus_trader is not installed in the current Python environment. "
            "Install it first with `pip install nautilus_trader`."
        )
    return Path(spec.origin).parent


def get_bundled_stubs_dir() -> Path:
    """Return the directory containing the bundled .pyi stub files."""
    return Path(__file__).parent / "stubs"


def get_installed_nautilus_trader_version() -> str | None:
    """Return the version of the installed nautilus_trader package."""
    try:
        from importlib.metadata import version
        return version("nautilus_trader")
    except Exception:
        return None


def install_stubs(target_dir: Path | None = None, force: bool = False) -> InstallResult:
    """Copy bundled .pyi stubs into the installed nautilus_trader package.

    Parameters
    ----------
    target_dir : Path, optional
        The nautilus_trader package directory. If not provided, it is auto-detected.
    force : bool
        If True, overwrite existing .pyi files. Otherwise skip them.
    """
    if target_dir is None:
        target_dir = find_nautilus_trader()

    stubs_dir = get_bundled_stubs_dir()
    if not stubs_dir.exists():
        raise RuntimeError(
            f"Bundled stubs directory not found at {stubs_dir}. "
            "The package may be corrupted."
        )

    copied: list[Path] = []
    skipped = 0

    for src_file in stubs_dir.rglob("*"):
        if not src_file.is_file():
            continue

        rel = src_file.relative_to(stubs_dir)
        dest = target_dir / rel

        if dest.exists() and not force:
            skipped += 1
            continue

        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_file, dest)
        copied.append(rel)

    # Write manifest of installed files (relative paths)
    manifest_path = target_dir / MANIFEST_FILE
    manifest_path.write_text(
        "\n".join(str(p).replace("\\", "/") for p in copied),
        encoding="utf-8",
    )

    return InstallResult(
        target_dir=target_dir,
        files_copied=len(copied),
        files_skipped=skipped,
    )


def uninstall_stubs(target_dir: Path | None = None) -> UninstallResult:
    """Remove previously installed stubs from the nautilus_trader package."""
    if target_dir is None:
        target_dir = find_nautilus_trader()

    manifest_path = target_dir / MANIFEST_FILE
    if not manifest_path.exists():
        return UninstallResult(target_dir=target_dir, files_removed=0)

    manifest = manifest_path.read_text(encoding="utf-8").splitlines()
    removed = 0

    for rel in manifest:
        rel = rel.strip()
        if not rel:
            continue
        file_path = target_dir / rel
        if file_path.exists():
            file_path.unlink()
            removed += 1
            # Try to remove empty parent directories (best effort)
            parent = file_path.parent
            while parent != target_dir and parent.exists():
                try:
                    parent.rmdir()  # only succeeds if empty
                    parent = parent.parent
                except OSError:
                    break

    manifest_path.unlink()

    return UninstallResult(target_dir=target_dir, files_removed=removed)


def is_installed(target_dir: Path | None = None) -> bool:
    """Check whether stubs have been installed into the package."""
    if target_dir is None:
        try:
            target_dir = find_nautilus_trader()
        except RuntimeError:
            return False
    return (target_dir / MANIFEST_FILE).exists()
