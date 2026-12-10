#!/usr/bin/env python3
"""download_video.py - universal video/audio downloader powered by yt-dlp.

Wraps yt-dlp with sensible defaults (safe filenames, retries, playlist guard),
verifies dependencies, and translates common failures into plain-language
causes and fixes. Works on Windows, macOS, and Linux.

Exit codes: 0 = all downloads succeeded, 1 = all failed, 2 = partial success,
3 = usage or environment error.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

INSTALL_HINTS = (
    "Install with:  pip install -U yt-dlp\n"
    "  (Windows: winget install yt-dlp | macOS: brew install yt-dlp)"
)

FFMPEG_HINTS = (
    "ffmpeg is missing. It is required to merge HD video+audio streams and for "
    "audio extraction (-x).\n"
    "  Install: winget install ffmpeg | choco install ffmpeg | "
    "brew install ffmpeg | apt install ffmpeg"
)

# Ordered list of (pattern, cause, fix). First match wins.
ERROR_PATTERNS = [
    (r"sign in|confirm you.?re not a bot|age.?restricted|inappropriate for",
     "The site is running a bot check or an age/consent gate.",
     "Retry with your browser session: --cookies-from-browser chrome "
     "(or edge/firefox/brave). Close the browser first if its profile is locked."),
    (r"private video|login required|members.?only|this video is private|"
     r"requested content is not available|account has been locked|join this channel",
     "This content requires a login.",
     "Retry with cookies: --cookies-from-browser chrome, or --cookies cookies.txt "
     "exported from a logged-in session."),
    (r"unable to extract|no video formats|nsig|player response|extractor",
     "yt-dlp's extractor for this site is likely outdated.",
     "Update first: pip install -U yt-dlp (or: yt-dlp -U), then retry. This fixes "
     "most sudden breakages."),
    (r"unsupported url",
     "No extractor recognizes this URL.",
     "Update yt-dlp; if it still fails, the site is unsupported. Check the URL is "
     "a direct link to the media page."),
    (r"http error 404|does not exist|no longer available|has been removed|404",
     "That media does not exist or was removed.",
     "Double-check the URL in a browser."),
    (r"geo.?restrict|not available in your country|blocked.*your country",
     "This content is geo-blocked in the current region.",
     "Use a proxy/VPN and pass it via --proxy (raw yt-dlp) or set system proxy."),
    (r"http error 403",
     "Server refused the request (stale extractor or throttling).",
     "Update yt-dlp, then retry; if it persists, add cookies or wait."),
    (r"too many requests|rate.?limit|429",
     "Rate limited by the server.",
     "Wait a while, download fewer items, or throttle with --limit-rate (raw yt-dlp)."),
    (r"ffmpeg|ffprobe",
     "ffmpeg is missing or failing.",
     FFMPEG_HINTS),
    (r"live event will begin|is currently live",
     "This is a live stream.",
     "Wait until it ends, or record live with --live-from-start (raw yt-dlp)."),
    (r"copyright claim|blocked.*copyright",
     "The content is blocked for copyright reasons.",
     "Nothing to do here; download is not possible for this item."),
]


def eprint(*args):
    print(*args, file=sys.stderr)


def find_runner():
    """Locate a usable yt-dlp executable. Returns (argv_prefix, version) or (None, None)."""
    candidates = []
    which = shutil.which("yt-dlp")
    if which:
        candidates.append([which])
    candidates.append([sys.executable, "-m", "yt_dlp"])
    which2 = shutil.which("yt_dlp")
    if which2:
        candidates.append([which2])
    for cand in candidates:
        try:
            proc = subprocess.run(
                cand + ["--version"],
                capture_output=True, text=True, timeout=60,
                encoding="utf-8", errors="replace",
            )
            if proc.returncode == 0:
                return cand, (proc.stdout or "").strip()
        except (OSError, subprocess.TimeoutExpired):
            continue
    return None, None


def resolve_format(quality):
    """Map -q value to a yt-dlp format selector."""
    if quality == "best":
        return "bestvideo*+bestaudio/best"
    if quality == "worst":
        return "worstvideo+worstaudio/worst"
    if re.fullmatch(r"\d{3,4}", quality):
        h = quality
        return f"bestvideo*[height<={h}]+bestaudio/best[height<={h}]/best"
    return quality  # advanced users may pass a raw format selector


def diagnose(text):
    low = (text or "").lower()
    for pattern, cause, fix in ERROR_PATTERNS:
        if re.search(pattern, low):
            return cause, fix
    tail = "\n".join((text or "").strip().splitlines()[-5:])
    return "Unrecognized error.", f"Last output lines:\n{tail}"


def build_cmd(args, url):
    if args.list_formats:
        cmd = ["--newline",
               "--no-playlist" if not args.playlist else "--yes-playlist",
               "-F"]
        if args.cookies_from_browser:
            cmd += ["--cookies-from-browser", args.cookies_from_browser]
        elif args.cookies_file:
            cmd += ["--cookies", args.cookies_file]
        return cmd + [url]

    outdir = args.output_dir
    tmpl = os.path.join(outdir, "%(title).120s [%(id)s].%(ext)s")
    cmd = [
        "--newline",
        "--no-playlist" if not args.playlist else "--yes-playlist",
        "--retries", "5",
        "--fragment-retries", "5",
        "--concurrent-fragments", "4",
        "--windows-filenames",
        "--no-simulate",
        "--print", "after_move:filepath",
        "-o", tmpl,
        "--no-overwrites",
    ]
    if args.overwrite:
        cmd.append("--force-overwrites")
    cmd += ["-f", resolve_format(args.quality)]
    if args.playlist_items:
        cmd += ["--playlist-items", args.playlist_items]
    if args.cookies_from_browser:
        cmd += ["--cookies-from-browser", args.cookies_from_browser]
    elif args.cookies_file:
        cmd += ["--cookies", args.cookies_file]
    if args.subs:
        langs = args.subs if isinstance(args.subs, str) else "en.*"
        cmd += ["--sub-langs", langs, "--write-subs", "--write-auto-subs", "--embed-subs"]
    if args.extract_audio:
        cmd += [
            "-x", "--audio-format", args.extract_audio,
            "--audio-quality", "0", "--embed-metadata",
        ]
        if args.thumbnail:
            cmd.append("--embed-thumbnail")
    cmd.append(url)
    return cmd


def run_one(runner, cmd):
    """Run yt-dlp once. Returns (ok, downloaded_paths, combined_output)."""
    env = dict(os.environ)
    env.setdefault("PYTHONIOENCODING", "utf-8")
    proc = subprocess.run(
        runner + cmd,
        capture_output=True, text=True, encoding="utf-8", errors="replace",
        env=env,
    )
    out = (proc.stdout or "") + "\n" + (proc.stderr or "")
    paths = []
    for line in (proc.stdout or "").splitlines():
        line = line.strip().strip('"')
        if line and len(line) < 500 and os.path.isfile(line):
            paths.append(line)
    seen, uniq = set(), []
    for p in paths:
        if p.lower() not in seen:
            seen.add(p.lower())
            uniq.append(p)
    return proc.returncode == 0, uniq, out


def human_size(path):
    try:
        n = os.path.getsize(path)
    except OSError:
        return "?"
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} TB"


def main():
    parser = argparse.ArgumentParser(
        description="Download videos/audio from any yt-dlp-supported platform.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""examples:
  %(prog)s "https://youtu.be/aqz-KE-bpKQ"
  %(prog)s "URL" -q 720 -o ./clips
  %(prog)s "URL" -x mp3 --thumbnail
  %(prog)s "https://instagram.com/p/XXXX/" --cookies-from-browser chrome
  %(prog)s "PLAYLIST_URL" --playlist --playlist-items 1-5
""",
    )
    parser.add_argument("urls", nargs="+", metavar="URL", help="media page URL(s)")
    parser.add_argument("-q", "--quality", default="best",
                        help="best (default) | worst | height like 1080 | raw format selector")
    parser.add_argument("-x", "--extract-audio", nargs="?", const="mp3", default=None,
                        metavar="FMT",
                        help="audio only; mp3 (default), m4a, opus, wav, flac...")
    parser.add_argument("-o", "--output-dir", default="./downloads",
                        help="destination directory (default: ./downloads)")
    g = parser.add_mutually_exclusive_group()
    g.add_argument("--cookies-from-browser", metavar="NAME",
                   help="chrome | firefox | edge | brave | safari | opera ...")
    g.add_argument("--cookies", dest="cookies_file", metavar="FILE",
                   help="Netscape-format cookies.txt file")
    parser.add_argument("--playlist", action="store_true",
                        help="allow full playlist/channel downloads")
    parser.add_argument("--playlist-items", metavar="SPEC",
                        help="with --playlist: e.g. 1-5, 3, 2,7,10-12")
    parser.add_argument("-F", "--list-formats", action="store_true",
                        help="list available formats instead of downloading")
    parser.add_argument("--subs", nargs="?", const="en.*", default=None, metavar="LANGS",
                        help="embed subtitles (default lang: en.*)")
    parser.add_argument("--thumbnail", action="store_true",
                        help="embed cover art into extracted audio")
    parser.add_argument("--overwrite", action="store_true",
                        help="redownload even if files already exist")
    parser.add_argument("--json", action="store_true",
                        help="print machine-readable JSON summary at the end")
    args = parser.parse_args()

    if args.extract_audio and args.list_formats:
        parser.error("-x cannot be combined with -F")

    if args.cookies_file and not os.path.isfile(args.cookies_file):
        eprint(f"error: cookies file not found: {args.cookies_file}")
        return 3

    runner, version = find_runner()
    if runner is None:
        eprint("error: yt-dlp is not installed or not importable.\n" + INSTALL_HINTS)
        return 3

    if not args.list_formats and shutil.which("ffmpeg") is None:
        eprint("warning: " + FFMPEG_HINTS + "\n")

    os.makedirs(args.output_dir, exist_ok=True)

    results, failures = [], []
    for i, url in enumerate(args.urls, 1):
        print(f"[{i}/{len(args.urls)}] {url}")
        if args.list_formats:
            proc = subprocess.run(runner + build_cmd(args, url))
            continue
        ok, paths, out = run_one(runner, build_cmd(args, url))
        if ok:
            for p in paths:
                print(f"  saved: {p} ({human_size(p)})")
            if not paths:
                print("  done (yt-dlp reported success but returned no file path; "
                      "check the output directory).")
            results.extend(paths)
        else:
            cause, fix = diagnose(out)
            eprint(f"  FAILED: {cause}\n  Suggested fix: {fix}")
            failures.append({"url": url, "cause": cause, "fix": fix})

    if args.list_formats:
        return 0

    print(f"\nSummary: {len(results)} file(s) downloaded, {len(failures)} failure(s), "
          f"output dir: {os.path.abspath(args.output_dir)}")
    if args.json:
        print(json.dumps({
            "downloads": [{"path": p, "bytes": os.path.getsize(p)} for p in results],
            "failures": failures,
            "output_dir": os.path.abspath(args.output_dir),
        }, ensure_ascii=False))

    if failures and results:
        return 2
    if failures:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
