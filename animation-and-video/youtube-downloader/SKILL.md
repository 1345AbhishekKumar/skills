---
name: youtube-downloader
description: Download a YouTube video from its URL at a user-specified quality (720p, 1080p, 2K, 4K, or best available). Trigger this whenever the user provides a YouTube link and asks to download, save, grab, fetch, or pull the video — even without the word "download" (e.g. "get this in 4K", "save this clip", "I want this video offline"). Defaults to 1080p when no quality is stated and automatically falls back to the nearest available resolution if the requested one doesn't exist for that video.
---

# YouTube Video Downloader

Downloads a single YouTube video from its URL via `yt-dlp`, capped at a target resolution.

## Prerequisites

Requires `yt-dlp` on PATH. Check first:

```bash
yt-dlp --version
```

If missing, install with `pip install yt-dlp --break-system-packages` (or `pip install yt-dlp` outside a system-managed environment). If installation fails (no network access, etc.), tell the user directly — do not attempt a workaround.

## Usage

```bash
python3 assets/download_youtube.py <URL> [--quality {720p,1080p,2k,4k,best}] [--output-dir DIR]
```

- `URL` — required, a YouTube video URL.
- `--quality` — default `1080p`. Caps resolution; yt-dlp automatically selects the best video+audio stream at or below this cap, so an unavailable exact resolution silently resolves to the next best one below it. No manual fallback logic needed on your end.
- `--output-dir` — default `./downloads`. Created if absent.

The script prints exactly one line on success: the absolute path of the final merged MP4. Report that path back to the user. Non-zero exit code + stderr message on any failure (bad URL, network error, yt-dlp missing, age/region-restricted video, etc.) — relay the stderr message verbatim rather than guessing at the cause.

## Mapping user phrasing to quality

| User says | `--quality` |
|---|---|
| "720p" | `720p` |
| "1080p" / "full HD" / "HD" | `1080p` |
| "2K" / "1440p" / "QHD" | `2k` |
| "4K" / "2160p" / "UHD" | `4k` |
| "best" / "highest" / "max quality" | `best` |
| unspecified | `1080p` (default — mention this assumption to the user) |

## Scope

This handles single-video URLs only. For a playlist or channel URL, ask the user to confirm whether they want the whole playlist before proceeding — the script as written targets one video.

## Legal/use note

This tool is for videos the user has the right to download (their own uploads, permissively-licensed or public-domain content, or otherwise authorized personal use). Don't use it to circumvent access restrictions (age-gates, region locks, paywalled/members-only content) or for content clearly not the user's to redistribute.
