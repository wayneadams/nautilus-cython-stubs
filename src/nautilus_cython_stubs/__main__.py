"""Command-line interface for nautilus-cython-stubs."""

from __future__ import annotations

import argparse
import sys

from nautilus_cython_stubs import __nautilus_trader_version__, __version__
from nautilus_cython_stubs.installer import (
    find_nautilus_trader,
    get_installed_nautilus_trader_version,
    install_stubs,
    is_installed,
    uninstall_stubs,
)


def cmd_install(args: argparse.Namespace) -> int:
    try:
        target = find_nautilus_trader()
    except RuntimeError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    installed_version = get_installed_nautilus_trader_version()
    if installed_version and installed_version != __nautilus_trader_version__:
        print(
            f"warning: stubs were generated for nautilus_trader "
            f"{__nautilus_trader_version__}, but {installed_version} is installed. "
            f"Some stubs may be inaccurate.",
            file=sys.stderr,
        )

    print(f"Installing stubs into: {target}")
    result = install_stubs(target_dir=target, force=args.force)
    print(f"  Files copied:  {result.files_copied}")
    if result.files_skipped:
        print(f"  Files skipped: {result.files_skipped} (use --force to overwrite)")
    print("Done.")
    return 0


def cmd_uninstall(args: argparse.Namespace) -> int:
    try:
        target = find_nautilus_trader()
    except RuntimeError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    if not is_installed(target):
        print("Stubs are not installed (no manifest found).")
        return 0

    print(f"Removing stubs from: {target}")
    result = uninstall_stubs(target_dir=target)
    print(f"  Files removed: {result.files_removed}")
    print("Done.")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    try:
        target = find_nautilus_trader()
    except RuntimeError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    installed_version = get_installed_nautilus_trader_version() or "unknown"
    stubs_installed = is_installed(target)

    print(f"nautilus-cython-stubs version: {__version__}")
    print(f"Stubs target version:          {__nautilus_trader_version__}")
    print(f"Installed nautilus_trader:     {installed_version}")
    print(f"Package directory:             {target}")
    print(f"Stubs installed:               {'yes' if stubs_installed else 'no'}")

    if installed_version != __nautilus_trader_version__:
        print()
        print(
            "warning: installed nautilus_trader version does not match the "
            "version these stubs were generated for. Some stubs may be inaccurate."
        )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="nautilus-cython-stubs",
        description="Install Cython type stubs into the nautilus_trader package.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__} (for nautilus_trader {__nautilus_trader_version__})",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    p_install = subparsers.add_parser("install", help="Install stubs into the package")
    p_install.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing .pyi files",
    )
    p_install.set_defaults(func=cmd_install)

    p_uninstall = subparsers.add_parser("uninstall", help="Remove installed stubs")
    p_uninstall.set_defaults(func=cmd_uninstall)

    p_status = subparsers.add_parser("status", help="Show installation status")
    p_status.set_defaults(func=cmd_status)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
