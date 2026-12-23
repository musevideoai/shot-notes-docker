"""Use the Shot Notes estimator on stdin, or pass a mounted CSV path."""
import csv
import sys
from muse_video_shot_notes import estimate, main

if __name__ == "__main__":
    if sys.argv[1:] in ([], ["-"]):
        sys.stdin.reconfigure(encoding="utf-8-sig", errors="strict", newline="")
        try:
            print(estimate(sys.stdin))
        except (OSError, csv.Error, ValueError) as exc:
            print(f"Invalid shot log: {exc}", file=sys.stderr)
            sys.exit(2)
    else:
        main()
