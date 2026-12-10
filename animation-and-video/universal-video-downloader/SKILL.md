---
name: universal-video-downloader
description: Download videos or audio from virtually any platform - YouTube, Instagram, Facebook, Twitter/X, TikTok, Vimeo, Reddit, Twitch, Pinterest, news sites, and 1000+ more - given just a URL. Handles quality selection (cap resolution or pick exact formats), audio-only extraction to MP3/M4A/OPUS/WAV/FLAC, playlists, subtitle embedding, and cookie-based authentication for private, members-only, or age-restricted content the user already has access to. Includes dependency checks and detailed error diagnostics with suggested fixes. Use this skill whenever the user wants to save, download, grab, rip, pull, or extract any video or audio from a web link - even if they never say the word download, do not name a platform, or simply paste a bare URL.
compatibility: Requires Python 3.8+ and yt-dlp. ffmpeg is needed for merging HD streams and audio conversion.
---

# Universal Video Downloader

Download video or audio from almost any site using [yt-dlp](https://github.com/yt-dlp/yt-dlp), the most broadly supported and actively maintained downloader available. Platforms change their players constantly; yt-dlp's extractors are updated within hours, which is why this skill routes everything through it rather than hand-rolled per-site logic.

## When to use

- The user pastes a URL (or mentions a platform by name) and wants the media saved locally
- They want a specific resolution (e.g. "720p so it's small"), or best available
- They want only the audio ("make me an MP3 of this talk")
- The content needs a login: private, unlisted, members-only, age-restricted
- Playlists/channels where they want some or all items

## Workflow

### Step 1 — Verify the environment

Run `yt-dlp --version`. If it fails, install it:

```bash
pip install -U yt-dlp          # any OS with Python
# Windows alternatives: winget install yt-dlp   |   choco install yt-dlp
# macOS: brew install yt-dlp   |   Debian/Ubuntu: apt install yt-dlp (often outdated - prefer pip)
```

Then check ffmpeg (`ffmpeg -version`). It matters because modern sites serve video and audio as separate streams; without ffmpeg, HD downloads fail or silently fall back to lower-quality combined streams, and `-x` audio extraction cannot work at all. Install it if missing (`winget install ffmpeg`, `brew install ffmpeg`, `apt install ffmpeg`).

### Step 1b — Ask which quality to download

Before downloading, determine the desired quality — never assume. If the user already specified a resolution (e.g. "720p", "1080p", "best", "worst") or said audio-only, use that. Otherwise ask explicitly: present choices 1080p, 720p, 480p, and Best available, and wait for the answer before running any download command. Map the answer to `-q 1080`, `-q 720`, `-q 480`, or `-q best` (and `-x mp3` for audio-only requests). This avoids wasting bandwidth on unwanted 4K files or delivering a lower resolution than expected.

### Step 2 — Download via the bundled script (primary path)

The script wraps yt-dlp with sensible defaults (safe filenames, retries, playlist guard), verifies dependencies, and turns cryptic failures into plain-language causes and fixes.

```
python <skill-dir>/scripts/download_video.py URL [URL...] [options]
```

| Option | Meaning |
|---|---|
| `-q, --quality` | `best` (default), `worst`, a height like `1080`, or a raw yt-dlp format selector |
| `-x, --extract-audio [FMT]` | Audio only; format `mp3` (default), `m4a`, `opus`, `wav`, `flac`... |
| `-o, --output-dir` | Destination folder (default `./downloads`) |
| `--cookies-from-browser NAME` | Reuse login session: `chrome`, `firefox`, `edge`, `brave`, `safari`, `opera` |
| `--cookies FILE` | Use a Netscape-format cookies.txt file instead |
| `--playlist` | Allow full playlist/channel download when the URL is one |
| `--playlist-items SPEC` | With `--playlist`: e.g. `1-5`, `3`, `2,7,10-12` |
| `-F, --list-formats` | List available formats, don't download |
| `--subs [LANGS]` | Embed subtitles (default `en.*`; e.g. `--subs en,de`) |
| `--thumbnail` | Embed cover art into extracted audio |
| `--overwrite` | Redownload even if files exist |
| `--json` | Machine-readable summary on stdout |

Examples:

```bash
python scripts/download_video.py "https://youtu.be/aqz-KE-bpKQ"
python scripts/download_video.py "URL" -q 720 -o ./clips
python scripts/download_video.py "URL" -x mp3 --thumbnail
python scripts/download_video.py "https://instagram.com/p/XXXX/" --cookies-from-browser chrome
python scripts/download_video.py "https://youtube.com/playlist?list=XXXX" --playlist --playlist-items 1-5
```

Always quote URLs in shell commands — many contain `&` or `?` that shells interpret. Prefer absolute paths to the script so it works regardless of working directory. After downloading, tell the user exactly where files were saved.

### Fallback — raw yt-dlp

If the script is unavailable, call yt-dlp directly with the same concepts:

```bash
yt-dlp -f "bv*[height<=1080]+ba/b[height<=1080]" URL      # cap at 1080p
yt-dlp -x --audio-format mp3 --embed-thumbnail URL        # MP3 with cover art
yt-dlp --cookies-from-browser firefox URL                 # authenticated
yt-dlp -F URL                                             # inspect formats first
yt-dlp --proxy socks5://127.0.0.1:9050 URL                # geo-blocked content
```

## Choosing quality sensibly

`best` can mean 4K files measured in gigabytes. Always follow Step 1b — ask the user rather than guessing. If they say "best" or "highest", use `-q best`; if they say "small" or don't care, `720p` is a good balanced suggestion. Use `worst` only for throwaway reference copies. For audio requests, skip quality and use `-x`.

## Private and login-gated content

Cookie auth works by replaying the user's own browser session, so anything they can watch logged-in becomes downloadable: private/unlisted videos they own, members-only content they subscribe to, age-gated videos. `--cookies-from-browser` reads directly from a local browser profile (close the browser first if the profile is locked); `--cookies cookies.txt` takes an exported file for headless setups. Two cautions worth passing to users: cookie files are live credentials (never commit, share, or log them), and this tool should only be used for content the user is authorized to access — respect copyright and platform terms.

## Diagnosing failures

The script prints **Likely cause** and **Suggested fix** for known failures; trust those first. Golden rule: *when a previously-working platform suddenly fails for every video, an outdated extractor is the cause ~90% of the time* — update yt-dlp before trying anything else (`pip install -U yt-dlp`, or `yt-dlp -U` for standalone binaries).

| Symptom | Cause → Fix |
|---|---|
| Sign in / not a bot / age-restricted | Bot or age check → retry with cookies |
| Private video / members-only / login required | Auth needed → cookies |
| Unable to extract / nsig / player errors | Stale extractor → update yt-dlp |
| Unsupported URL | Unknown/new site → update yt-dlp; else unsupported |
| HTTP 403 / rate limit / 429 | Throttling → wait, add cookies, or `--limit-rate` |
| Geo-blocked | Region lock → proxy/VPN |
| ffmpeg errors during merge/-x | Missing/broken ffmpeg → install |

## Platform quirks

- **YouTube**: aggressive bot checks on datacenter IPs; residential + cookies usually clears them
- **Instagram/Facebook**: most content requires cookies, even public posts
- **Twitter/X, TikTok, Reddit**: usually anonymous; use the permalink/status URL
- **Vimeo**: private videos may need `--username`/`--password` instead of cookies
- **DRM services** (Netflix, Spotify, Disney+...): out of scope — yt-dlp cannot bypass DRM, don't try

## Report back

On success: list saved file paths and sizes. On partial failure: what succeeded, plus each failure's likely cause and fix. Never silently drop failures.
