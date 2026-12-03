import sys
import importlib
from importlib.metadata import version, PackageNotFoundError

MIN_PYTHON = (3, 13)
PACKAGE = "justcallquant"


def check_python():
    v = sys.version_info
    if v[:2] != MIN_PYTHON:
        raise RuntimeError(
            f"Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+ required, found {v.major}.{v.minor}.{v.micro}"
        )
    return f"Python {v.major}.{v.minor}.{v.micro}"


def check_import(name):
    try:
        importlib.import_module(name)
    except ImportError as e:
        raise RuntimeError(f"Cannot import '{name}': {e}") from e
    return f"{name} importable"


def check_version(dist):
    try:
        return f"{dist} version {version(dist)}"
    except PackageNotFoundError as e:
        raise RuntimeError(
            f"Package metadata for '{dist}' not found (not installed?)"
        ) from e


def main():
    print("=== JustCallQuant Environment Check ===")
    checks = [
        check_python,
        lambda: check_import(PACKAGE),
        lambda: check_import("pytest"),
        lambda: check_version(PACKAGE),
    ]

    failed = 0
    for check in checks:
        try:
            print(f"[OK]   {check()}")
        except RuntimeError as e:
            print(f"[FAIL] {e}")
            failed += 1

    if failed:
        print(f"\n{failed} check(s) failed.")
        sys.exit(1)
    print("\nEnvironment verification completed successfully.")


if __name__ == "__main__":
    main()