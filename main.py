#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest entry generator."""

import os
import sys


def get_output_path() -> str:
    """Get output path from environment variables with fallback."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_file = os.environ.get("OUTPUT", "entry.txt")
    return os.path.join(output_dir, output_file)


def validate_entry(entry: str) -> bool:
    """Validate entry is 1-160 characters."""
    return 1 <= len(entry) <= 160


def main() -> int:
    # v3 candidate - final entry
    entry = "Sorry I'm late. The elevator stopped at every floor to collect nobody, and I stayed polite until floor nine, when I started applauding."

    if not validate_entry(entry):
        print(f"Entry length {len(entry)} exceeds 160 characters", file=sys.stderr)
        return 1

    output_path = get_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w") as f:
        f.write(entry)

    print(f"Written {len(entry)} chars to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())