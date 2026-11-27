"""news-image-20261126 entry for account b116 (layout V112).

Stdlib-only runner: copies the pre-rendered entry.png from this repo
into MAKEFUN_OUTPUT_DIR. No third-party imports: the grader runs with
the standard library only, so PIL / numpy must never be imported here.
The image itself is rendered at build time by gen.py (Pillow) and is
committed to the repo as entry.png next to this file.
"""

import os
import shutil

SRC_NAME = "entry.png"
MAX_BYTES = 1048576  # 1 MiB cap from RULES.txt


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SRC_NAME)
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing from repo")
    if os.path.getsize(src) > MAX_BYTES:
        raise SystemExit("entry.png exceeds 1 MiB cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return dst


if __name__ == "__main__":
    # One line on stdout: the destination path, so a log can confirm it.
    print(main())
