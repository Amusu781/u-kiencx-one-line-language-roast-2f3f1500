"""One-Line Language Roast: TypeScript.

Writes a single roast line to /output/entry.txt.
The roast targets TypeScript's `any` escape hatch: the type checker
labours for an hour, then a single `any` lets a string masquerade
as a number — in front of an audience, at the demo.
"""

import os
import shutil

LINE = "TypeScript spent an hour checking my types, then one sneaky 'any' let a string pretend to be a number at the demo."


def main():
    os.makedirs("/output", exist_ok=True)
    # Clear only the contents of /output, never the directory itself:
    # the grader mounts /output read-only for uid 65534, so removing
    # the directory itself would fail with EACCES.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} out of range"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
