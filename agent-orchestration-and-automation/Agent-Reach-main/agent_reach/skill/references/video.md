# Video & Podcasts

Subtitles and transcripts for YouTube, Bilibili, and Xiaoyuzhou podcasts.

## YouTube (yt-dlp)

### Get Video Metadata

```bash
yt-dlp --dump-json "URL"
```

### Download Subtitles

```bash
# Download subtitles (without downloading the video)
yt-dlp --write-sub --write-auto-sub --sub-lang "zh-Hans,zh,en" --skip-download -o "/tmp/%(id)s" "URL"

# Then read the .vtt file
cat /tmp/VIDEO_ID.*.vtt
```

### Get Comments

```bash
# Extract comments (best-effort, completeness not guaranteed)
yt-dlp --write-comments --skip-download --write-info-json \
  --extractor-args "youtube:max_comments=20" \
  -o "/tmp/%(id)s" "URL"
# Comments are in the comments field of .info.json
```

### Search Videos

```bash
yt-dlp --dump-json "ytsearch5:query"
```

> **Subtitles Note**: Manually uploaded subtitles are reliably extracted; auto-generated subtitles may contain duplicate lines across intervals and need post-processing.
> **Comments Note**: `--write-comments` is based on web scraping (not the official YouTube Data API), so some comments may be omitted.

### No Subtitles Fallback: Whisper Audio Transcription

```bash
# Fallback when video has no subtitles: download audio and transcribe with Whisper (Groq free key supported)
agent-reach transcribe "https://www.youtube.com/watch?v=VIDEO_ID"
agent-reach transcribe ./local_audio.mp3 -o /tmp/transcript.txt
```

> `agent-reach transcribe` only accepts public http(s) URLs or local audio files. When searching with `ytsearch5:`, first pick the specific video URL from the yt-dlp results, then transcribe.
> Configure key in advance: `agent-reach configure groq-key gsk_xxx` (free at console.groq.com)
> or `agent-reach configure openai-key sk-xxx`. Default is auto mode: automatically downgrades to openai if groq fails.

## Bilibili (bili-cli primary, OpenCLI for subtitles)

> ⚠️ **Do NOT use yt-dlp to read Bilibili**: Bilibili risk control completely blocks yt-dlp with HTTP 412 (verified: latest versions, direct connection, proxy, and with cookies are all ineffective). yt-dlp is only for YouTube.

### Video Details / Search / Hot / Rankings (bili-cli, read-only without login)

```bash
# Video details (title / creator / duration / interaction stats / subtitle availability)
bili video BVxxx

# Search videos
bili search "query" --type video -n 5

# Hot videos / Leaderboard
bili hot -n 10
bili rank -n 10

# Download audio and split into ASR-ready WAV (use with agent-reach transcribe when subtitles are missing)
bili audio BVxxx
```

### Subtitles (OpenCLI, requires desktop Chrome)

```bash
# Sentence-by-sentence subtitles with timestamps
opencli bilibili subtitle BVxxx

# OpenCLI can also search / read video metadata (fallback)
opencli bilibili search "query" -f yaml
opencli bilibili video BVxxx -f yaml
```

### Zero-Config Fallback: Direct Search API Call

```bash
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
curl -s -c /tmp/bili_ck.txt -o /dev/null -A "$UA" "https://www.bilibili.com/"
curl -s -b /tmp/bili_ck.txt -A "$UA" -e "https://www.bilibili.com/" \
  "https://api.bilibili.com/x/web-interface/search/all/v2?keyword=QUERY&page=1"
```

> **Installing bili-cli**: `pipx install bilibili-cli` (upstream unmaintained since 2026-03 but verified healthy; read-only usage does not require login, `bili login` with QR scan can unlock personal features such as feeds and favorites).

## Xiaoyuzhou Podcast

### Transcribe Single Episode (Optional --polish for enhanced punctuation)

```bash
# Output Markdown file to /tmp/. --polish uses Llama 3.3 70B to add punctuation and reasonable paragraph breaks
~/.agent-reach/tools/xiaoyuzhou/transcribe.sh --polish "https://www.xiaoyuzhoufm.com/episode/EPISODE_ID"
```

> The transcription prompt requests Whisper to output punctuation; if punctuation quality is still not ideal, add `--polish` to use free Llama 3.3 70B on Groq to refine punctuation and formatting (~7 seconds extra for a 9-minute podcast). Each polished transcription adds one round of LLM call, use as needed.

### Prerequisites

1. **ffmpeg**: `brew install ffmpeg` / scoop / apt
2. **Groq API Key** (Free): https://console.groq.com/keys
3. **Configure Key**: `agent-reach configure groq-key YOUR_KEY`
4. **First Run**: `agent-reach install --env=auto` to install tools

### Check Status

```bash
agent-reach doctor
```

> Output Markdown files are saved to `/tmp/` by default.

## Selection Guide

| Scenario | Recommended Tool |
|----------|------------------|
| YouTube Subtitles | yt-dlp |
| Bilibili Video Details / Search | bili-cli |
| Bilibili Subtitles | opencli bilibili subtitle |
| Podcast Transcription | Xiaoyuzhou transcribe.sh |
| Audio/Video without subtitles | agent-reach transcribe (for Bilibili audio, run `bili audio` first) |
