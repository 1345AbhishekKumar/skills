#!/usr/bin/env python3
"""Download a single YouTube video at a capped quality via yt-dlp."""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

QUALITY_MAP = {
    "720p": "bestvideo[height<=720]+bestaudio/best[height<=720]",
    "1080p": "bestvideo[height<=1080]+bestaudio/best[height<=1080]",
    "2k": "bestvideo[height<=1440]+bestaudio/best[height<=1440]",
    "4k": "bestvideo[height<=2160]+bestaudio/best[height<=2160]",
    "best": "bestvideo+bestaudio/best",
}


def download(url: str, quality: str, output_dir: str) -> str:
    if shutil.which("yt-dlp") is None:
        print("yt-dlp not found on PATH. Install with: pip install yt-dlp", file=sys.stderr)
        sys.exit(1)

    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        "yt-dlp",
        "-f", QUALITY_MAP[quality],
        "--merge-output-format", "mp4",
        "-o", str(out_dir / "%(title).200B [%(id)s].%(ext)s"),
        # After any postprocessing/merging, print the final file path on its
        # own line — far more reliable than scraping normal stdout for a
        # "Destination:" string.
        "--print", "after_move:filepath",
        "--no-simulate",
        url,
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(result.stderr.strip() or "yt-dlp failed with no error output.", file=sys.stderr)
        sys.exit(result.returncode)

    # --print emits the path as the last non-empty stdout line.
    lines = [l.strip() for l in result.stdout.splitlines() if l.strip()]
    if not lines:
        print("Download reported success but no output path was returned.", file=sys.stderr)
        sys.exit(1)

    return lines[-1]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download a YouTube video at a capped quality.")
    parser.add_argument("url", help="YouTube video URL")
    parser.add_argument(
        "--quality", default="1080p", choices=list(QUALITY_MAP),
        help="Resolution cap (default: 1080p). Falls back to nearest available below this.",
    )
    parser.add_argument("--output-dir", default="./downloads", help="Save directory (default: ./downloads)")
    args = parser.parse_args()

    path = download(args.url, args.quality, args.output_dir)
    print(path)
