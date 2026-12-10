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
