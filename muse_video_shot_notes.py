"""Check planned shots in a CSV and estimate Muse Video 2.0 credits."""

import argparse
import csv
from pathlib import Path
from typing import TextIO

CREDITS_PER_SECOND = 4
RATIOS = {"16:9", "9:16", "1:1", "4:3", "3:4", "21:9"}
REQUIRED = {"clip_id", "status", "aspect_ratio", "requested_duration_s"}


def estimate(source: TextIO) -> str:
    """Return the complete report or raise ValueError for an invalid shot log."""
    rows = csv.reader(source, strict=True, skipinitialspace=True)
    header = next((row for row in rows if row), [])
    columns = [name.strip() for name in header]
    missing = REQUIRED.difference(columns)
    if missing:
        raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
    if len(set(columns)) != len(columns):
        raise ValueError("Duplicate column name")

    seen = set()
    lines = []
    total = 0
    for row in rows:
        if not row:
            continue
        if len(row) != len(columns):
            raise ValueError(f"Line {rows.line_num}: expected {len(columns)} fields")
        shot = dict(zip(columns, (value.strip() for value in row)))
        clip = shot["clip_id"]
        if not clip or not shot["status"]:
            raise ValueError(f"Line {rows.line_num}: missing clip_id or status")
        if clip in seen:
            raise ValueError(f"Duplicate clip_id: {clip}")
        seen.add(clip)
        if shot["status"].lower() != "planned":
            continue

        ratio = shot["aspect_ratio"]
        if ratio not in RATIOS:
            raise ValueError(f"{clip}: unsupported aspect ratio {ratio}")
        duration = shot["requested_duration_s"]
        if not duration.isascii() or not duration.isdecimal() or not 4 <= int(duration) <= 30:
            raise ValueError(f"{clip}: expected a whole number of seconds from 4 to 30")
        seconds = int(duration)
        total += seconds
        lines.append(f"{clip}  {ratio}  {seconds}s  {seconds * CREDITS_PER_SECOND} credits")

    planned = len(lines)
    lines.append(f"Planned: {planned} | Skipped: {len(seen) - planned}")
    lines.append(
        f"Estimated: {total}s at {CREDITS_PER_SECOND} credits/s = "
        f"{total * CREDITS_PER_SECOND} credits"
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path, help="UTF-8 shot log")
    args = parser.parse_args()
    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as source:
            print(estimate(source))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
