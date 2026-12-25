#!/usr/bin/env python3
"""Print the WCAG 2 contrast ratio of two hex colors.

Usage: contrast.py COLOR COLOR
A color is 3 or 6 hex digits, with or without a leading "#".
"""
import re
import sys

USAGE = "usage: contrast.py COLOR COLOR  (3 or 6 hex digits, '#' optional)"
LEVELS = (
    ("AA normal text", 4.5),
    ("AA large text", 3.0),
    ("AAA normal text", 7.0),
    ("AAA large text", 4.5),
)


def luminance(color):
    """WCAG 2 relative luminance of a hex color; None when it is not one."""
    digits = color[1:] if color.startswith("#") else color
    if not re.fullmatch(r"[0-9a-fA-F]{3}|[0-9a-fA-F]{6}", digits):
        return None
    if len(digits) == 3:
        digits = "".join(d * 2 for d in digits)
    linear = []
    for i in (0, 2, 4):
        c = int(digits[i:i + 2], 16) / 255
        linear.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def main(argv):
    lums = [luminance(a) for a in argv]
    if len(lums) != 2 or None in lums:
        print(USAGE, file=sys.stderr)
        return 2
    ratio = (max(lums) + 0.05) / (min(lums) + 0.05)
    print(f"Contrast ratio: {ratio:.2f}:1")
    for name, minimum in LEVELS:
        print(f"{name} ({minimum:g}:1): {'pass' if ratio >= minimum else 'fail'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
