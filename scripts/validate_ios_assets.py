#!/usr/bin/env python3
"""Validate iOS App Store screenshot files against Apple pixel specifications.

This validator deliberately checks only portable file invariants. Confirm the
target device families and current App Store Connect requirements before upload.
"""
import argparse
from pathlib import Path

from PIL import Image

# From Apple's App Store Connect screenshot specifications, current Dec 2026.
IPHONE_PORTRAIT_SIZES = {
    (1260, 2736), (1290, 2796), (1320, 2868),  # Dynamic Island large
    (1179, 2556), (1206, 2622),                # Dynamic Island medium
    (1170, 2532), (1125, 2436), (1080, 2340),  # Face ID medium
    (1284, 2778), (1242, 2688),                # Face ID large
    (1242, 2208), (750, 1334), (640, 1136), (640, 1096),
}


def validate(path: Path) -> list[str]:
    problems: list[str] = []
    try:
        with Image.open(path) as image:
            if image.format not in {"PNG", "JPEG"}:
                problems.append(f"unsupported format {image.format}; use PNG or JPEG")
            if image.size not in IPHONE_PORTRAIT_SIZES:
                problems.append(f"{image.width}x{image.height} is not an accepted iPhone portrait size")
            if image.mode not in {"RGB", "L"}:
                problems.append(f"mode {image.mode} may contain alpha or nonstandard channels; export RGB without transparency")
            if "transparency" in image.info:
                problems.append("contains transparency; App Store screenshots cannot include alpha")
    except OSError as error:
        problems.append(f"cannot read image: {error}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate iPhone App Store screenshot assets")
    parser.add_argument("paths", nargs="+", help="PNG/JPEG file(s) or directories to validate")
    args = parser.parse_args()
    files: list[Path] = []
    for raw_path in args.paths:
        path = Path(raw_path)
        files.extend(sorted(path.glob("*")) if path.is_dir() else [path])
    files = [path for path in files if path.suffix.lower() in {".png", ".jpg", ".jpeg"}]
    if not files:
        print("No PNG or JPEG files found.")
        return 1
    failed = 0
    for path in files:
        problems = validate(path)
        if problems:
            failed += 1
            print(f"FAIL {path}: {'; '.join(problems)}")
        else:
            print(f"PASS {path}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
