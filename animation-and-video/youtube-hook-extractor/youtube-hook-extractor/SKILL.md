---
name: youtube-hook-extractor
description: Extract thumbnails and metadata (title, description, tags) from top trending YouTube videos in a niche for last 24h or month.
disable-model-invocation: true
---

# YouTube Hook Extractor

Extract the **visual hook** (thumbnail) and **textual hooks** (title, description, tags, statistics) from the most viewed YouTube videos in a given niche, within a configurable time window (24h or 1 month). This skill uses `yt-dlp` and `requests` – no Google API required.

---

## When to use

- You need to study what makes a video clickable in a specific niche.
- You want to gather thumbnails and titles for trend analysis.
- You are building a content inspiration dataset.

**Invoke** by typing `youtube-hook-extractor` and providing:
- `niche` – search keyword (e.g., "gaming", "cooking")
- `timeframe` – `24h` or `1m`
- `top_n` – how many top videos to process (default 5)
- `download_video` – `true`/`false` (default `false`)

---

## Steps

### 1. Configure the search

- Receive `niche`, `timeframe`, `top_n`, and `download_video`.
- Map `timeframe` to YouTube’s time filter: `qdr:d` for 24h, `qdr:m` for 1 month.

**Completion criterion:** All parameters are validated and mapped.

---

### 2. Fetch top video URLs

- Build the search URL: `https://www.youtube.com/results?search_query={niche}&sort=viewCount&tbs={filter}`
- Use `yt-dlp` with `extract_flat=True` to parse the results.
- Extract video IDs, titles, and view counts; sort by view count descending.
- Keep only the top `top_n`.

**Completion criterion:** A list of `top_n` video URLs with titles and view counts is obtained. If fewer than `top_n` results exist, use what is available.

---

### 3. For each video, extract metadata and download thumbnail

For each video in the list:

- Create a safe folder name using the video ID and sanitised title.
- Run `yt-dlp` again with `extract_flat=False` to fetch full metadata (description, tags, channel, stats, thumbnails).
- Choose the best available thumbnail (prefer `maxres` > `hqdefault`).
- Download the thumbnail using `requests` and save as `thumbnail.jpg`.
- Write a `hooks.txt` file containing:
  - Title
  - Channel name
  - View/like/comment counts
  - Upload date
  - First 500 characters of description (the “copy hook”)
  - Tags (comma separated)
  - Categories

**Completion criterion:** Each video has a folder with `thumbnail.jpg` and `hooks.txt`. All selected videos are processed.

---

### 4. (Optional) Download the video file

If `download_video` is `true`, use `yt-dlp` to download the video (best quality ≤720p) into the same folder.

**Completion criterion:** Video file exists alongside the other outputs.

---

### 5. Report completion

- Print a summary of processed videos.
- State the output directory (`youtube_hooks/` by default).

**Completion criterion:** The human is informed that the extraction is complete, and the location of the results is clear.

---

## Implementation

The skill is implemented as a single Python script. Place it in your workspace and run it with the appropriate arguments. The script handles all steps above.

### Dependencies

```bash
pip install yt-dlp requests
```

### Script location

Save the script as `extract_youtube_hooks.py` in your project directory.

### Example usage

```bash
python extract_youtube_hooks.py --niche "gaming" --timeframe 24h --top 5 --download-video false
```

Full script is provided in the **Reference** section below.

---

## Reference

### Full Python script

```python
import os
import json
import time
import argparse
import requests
import yt_dlp
from datetime import datetime

def get_top_videos(niche, timeframe="24h", limit=10):
    """Fetch top viewed video URLs for a niche within a timeframe."""
    tbs_map = {"24h": "qdr:d", "1m": "qdr:m"}
    tbs = tbs_map.get(timeframe, "qdr:d")
    search_url = f"https://www.youtube.com/results?search_query={niche}&sort=viewCount&tbs={tbs}"

    ydl_opts = {
        "quiet": True,
        "extract_flat": True,
        "ignoreerrors": True,
        "no_warnings": True,
    }

    videos = []
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(search_url, download=False)
            if info and "entries" in info:
                for entry in info["entries"]:
                    if entry is None:
                        continue
                    view_count = entry.get("view_count")
                    if view_count is None:
                        continue
                    video_id = entry.get("id")
                    if not video_id:
                        continue
                    videos.append({
                        "id": video_id,
                        "url": f"https://www.youtube.com/watch?v={video_id}",
                        "title": entry.get("title", "N/A"),
                        "view_count": int(view_count),
                    })
        except Exception as e:
            print(f"Search error: {e}")
            return []

    videos.sort(key=lambda x: x["view_count"], reverse=True)
    return videos[:limit]

def sanitize_filename(name):
    return "".join(c for c in name if c.isalnum() or c in " ._-").strip()

def extract_hooks_and_thumbnail(video_data, output_dir, download_video=False):
    video_id = video_data["id"]
    url = video_data["url"]
    title = video_data["title"]

    safe_title = sanitize_filename(title)[:50]
    video_folder = os.path.join(output_dir, f"{video_id}_{safe_title}")
    os.makedirs(video_folder, exist_ok=True)

    print(f"\n📥 Processing: {title}")

    ydl_opts = {
        "quiet": True,
        "ignoreerrors": True,
        "no_warnings": True,
        "extract_flat": False,
    }

    metadata = {}
    thumbnail_url = None

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(url, download=False)
            if not info:
                print("   ⚠ Could not fetch metadata.")
                return

            thumbnails = info.get("thumbnails", [])
            if thumbnails:
                for t in thumbnails:
                    if t.get("height") and t["height"] >= 1080:
                        thumbnail_url = t["url"]
                        break
                if not thumbnail_url:
                    thumbnail_url = thumbnails[-1]["url"]

            metadata = {
                "title": info.get("title", ""),
                "description": info.get("description", ""),
                "tags": info.get("tags", []),
                "channel": info.get("channel", ""),
                "view_count": info.get("view_count", 0),
                "like_count": info.get("like_count", 0),
                "comment_count": info.get("comment_count", 0),
                "upload_date": info.get("upload_date", ""),
                "duration": info.get("duration", 0),
                "categories": info.get("categories", []),
            }

        except Exception as e:
            print(f"   ❌ Metadata error: {e}")
            return

    if thumbnail_url:
        try:
            response = requests.get(thumbnail_url, timeout=10)
            if response.status_code == 200:
                thumb_path = os.path.join(video_folder, "thumbnail.jpg")
                with open(thumb_path, "wb") as f:
                    f.write(response.content)
                print(f"   🖼 Thumbnail saved: {thumb_path}")
            else:
                print(f"   ⚠ Could not download thumbnail (HTTP {response.status_code})")
        except Exception as e:
            print(f"   ❌ Thumbnail download error: {e}")

    hook_file = os.path.join(video_folder, "hooks.txt")
    with open(hook_file, "w", encoding="utf-8") as f:
        f.write("=" * 60 + "\n")
        f.write("🎯 VIDEO HOOKS & METADATA\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"📌 TITLE (The Hook):\n{metadata.get('title', 'N/A')}\n\n")
        f.write(f"👤 CHANNEL: {metadata.get('channel', 'N/A')}\n")
        f.write(f"👁 VIEWS: {metadata.get('view_count', 0):,}\n")
        f.write(f"👍 LIKES: {metadata.get('like_count', 0):,}\n")
        f.write(f"💬 COMMENTS: {metadata.get('comment_count', 0):,}\n")
        f.write(f"📅 UPLOADED: {metadata.get('upload_date', 'N/A')}\n")
        f.write(f"⏱ DURATION: {metadata.get('duration', 0)} seconds\n\n")
        f.write("-" * 60 + "\n")
        f.write("📝 DESCRIPTION (First 500 chars – hook copy):\n")
        desc = metadata.get("description", "")
        f.write(desc[:500] + ("..." if len(desc) > 500 else "") + "\n\n")
        f.write("-" * 60 + "\n")
        f.write("🏷 TAGS / KEYWORDS:\n")
        tags = metadata.get("tags", [])
        if tags:
            f.write(", ".join(tags) + "\n")
        else:
            f.write("(No tags found)\n")
        f.write("\n" + "-" * 60 + "\n")
        f.write("📂 CATEGORIES: " + ", ".join(metadata.get("categories", [])) + "\n")

    print(f"   📄 Hooks saved: {hook_file}")

    if download_video:
        print("   ⬇ Downloading video (this may take a while)...")
        video_opts = {
            "outtmpl": os.path.join(video_folder, "%(title)s.%(ext)s"),
            "format": "best[height<=720]",
            "quiet": True,
            "ignoreerrors": True,
        }
        with yt_dlp.YoutubeDL(video_opts) as ydl_vid:
            try:
                ydl_vid.download([url])
                print("   ✅ Video downloaded.")
            except Exception as e:
                print(f"   ❌ Video download error: {e}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--niche", required=True, help="Search keyword, e.g. 'gaming'")
    parser.add_argument("--timeframe", default="24h", choices=["24h", "1m"], help="Time window")
    parser.add_argument("--top", type=int, default=5, help="Number of top videos to process")
    parser.add_argument("--download-video", action="store_true", help="Also download MP4")
    parser.add_argument("--output", default="youtube_hooks", help="Output directory")
    args = parser.parse_args()

    print(f"🔍 Searching top {args.top} videos for '{args.niche}' in the last {args.timeframe}...")
    top_videos = get_top_videos(args.niche, args.timeframe, args.top)

    if not top_videos:
        print("No videos found.")
        return

    print(f"✅ Found {len(top_videos)} videos.\n")

    os.makedirs(args.output, exist_ok=True)

    for idx, video in enumerate(top_videos, 1):
        print(f"\n--- [{idx}/{len(top_videos)}] ---")
        extract_hooks_and_thumbnail(video, args.output, args.download_video)
        time.sleep(1)

    print(f"\n✨ All done! Check the '{args.output}' folder.")

if __name__ == "__main__":
    main()
```

### Usage notes

- **Rate limiting** – Add `time.sleep()` if running frequently; YouTube may block IPs.
- **Legal** – This scrapes YouTube, which is against ToS. Use for personal, educational purposes only.
- **Ethics** – Downloaded content should not be redistributed; respect copyright.

---

## Failure modes & remedies

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| No videos found | Niche too narrow or timeframe too short | Widen niche or use `1m` |
| Thumbnail not downloaded | URL parsing issue; fallback missing | Check `thumbnails` list; add fallback logic |
| Metadata missing | Video restricted or private | Skip that video (script ignores errors) |
| IP blocked | Too many requests | Increase sleep time; use proxies |
| Script hangs | Large video download | Set `--download-video false` for speed |

---

## Leading word

**Harvest** – this skill *harvests* the visual and textual hooks from YouTube’s top performers, systematically gathering the elements that drive clicks and engagement. Use “harvest” in conversation to trigger the skill’s intent.
