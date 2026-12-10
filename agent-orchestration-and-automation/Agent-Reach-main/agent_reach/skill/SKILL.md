---
name: agent-reach
description: >
  MUST USE when user wants to research/search/look up/find anything
  on the internet — e.g. "do a deep dive on X", "research X for me", "search for X",
  "see what people say about X", "what discussions are there about X", "research this topic".

  Also MUST USE when user mentions any platform or shares any URL/link:
  Xiaohongshu/RED/xhs, Twitter/X, Bilibili/bili, Reddit, Facebook,
  Instagram, V2EX, LinkedIn/jobs/recruiting, YouTube, GitHub code search, Xiaoyuzhou podcast,
  Xueqiu/stock quotes, RSS feeds, or any web URL.

  15 platforms, multi-backend routing (OpenCLI / per-platform CLIs / APIs).
  Zero config for 6 channels. Run `agent-reach doctor --json` to see which
  backend serves each platform right now.

  NOT for: content processing like writing reports / data analysis / translation (this skill is only responsible for fetching content from the internet);
  posting / commenting / liking and other write operations; platforms that already have a dedicated skill (use the dedicated skill first).

  [Routing Method] SKILL.md contains routing tables and common commands. For complex scenarios, read the corresponding category documentation in references/*.md as needed.
  Categories: search / social (Xiaohongshu/Twitter/Bilibili/V2EX/Reddit/Facebook/Instagram) / career (LinkedIn) / dev (GitHub) / web (web pages/articles/RSS) / video (YouTube/Bilibili/podcasts).
triggers:
  - research: research/deep dive/investigate/learn more
  - search: search/look up/find/check/see what people say
  - social:
    - Xiaohongshu: xiaohongshu/xhs/redbook/red
    - Twitter: twitter/x.com/tweets
    - Bilibili: bilibili/bili
    - V2EX: v2ex
    - Reddit: reddit
    - Facebook: facebook/fb/facebook groups
    - Instagram: instagram/ig
  - career: recruitment/jobs/job hunting/linkedin/career
  - dev: github/code/repository/gh/issue/pr/branch/commit
  - web: webpage/url/link/article/rss/read this/open this
  - video: youtube/video/podcast/subtitles/xiaoyuzhou/transcript/yt
  - finance: xueqiu/stocks/stock/market/funds
metadata:
  openclaw:
    homepage: https://github.com/Panniantong/Agent-Reach
---

# Agent Reach — Internet Capability Router

15 platforms, multi-backend. **When this skill exists, you must use it to access these platforms; do not invent your own solutions.**

## Standing Rules (Apply Throughout)

1. **Check health before acting**: For multi-backend / login-required platforms (Xiaohongshu/Reddit/Bilibili/Twitter/Facebook/Instagram), first run
   `agent-reach doctor --json`, and select the command group according to each platform's `active_backend` field.
2. **Declare what you are using**: Before starting work, say "Using agent-reach's [Platform] / [Backend]".
3. **Handle failures according to the retry chains in references/**; do not guess commands blindly.
4. **Comprehensive research tasks**: Combine multiple platforms (Exa search + Twitter/Reddit for discussions + Xiaohongshu/Bilibili for Chinese content), collect in parallel, and then synthesize.
5. **Watch versions for the user**: After completing a major research / multi-platform task, run
   `agent-reach check-update` (very fast, just one API call). If there is a new version, attach a line in the wrap-up report:
   "A new version vX.Y.Z of Agent Reach is available. Simply copy this message to update: Update Agent Reach for me:
   https://raw.githubusercontent.com/Panniantong/agent-reach/main/docs/update.md".
   Do not interrupt the current task to update, and do not repeatedly remind about the same version.

## Routing Table

| User Intent | Category | Detailed Documentation |
|-------------|----------|------------------------|
| Web search / code search | search | [references/search.md](references/search.md) |
| Xiaohongshu / Twitter / Bilibili / V2EX / Reddit / Facebook / Instagram | social | [references/social.md](references/social.md) |
| Recruiting / Jobs / LinkedIn | career | [references/career.md](references/career.md) |
| GitHub / Code | dev | [references/dev.md](references/dev.md) |
| Web pages / Articles / RSS | web | [references/web.md](references/web.md) |
| YouTube / Bilibili / Podcast subtitles | video | [references/video.md](references/video.md) |

## Zero-Config Quick Commands

```bash
# Exa web search
mcporter call 'exa.web_search_exa(query: "query", numResults: 5)'

# Universal web page reader
curl -s "https://r.jina.ai/URL"

# GitHub search
gh search repos "query" --sort stars --limit 10

# YouTube subtitles (Note: Do NOT use yt-dlp for Bilibili, see video.md)
yt-dlp --write-sub --skip-download -o "/tmp/%(id)s" "URL"

# V2EX hot topics
curl -s "https://www.v2ex.com/api/topics/hot.json" -H "User-Agent: agent-reach/1.0"

# Bilibili search (bili-cli, no login required)
bili search "query" --type video -n 5
```

## Login-Required Platforms (Select commands by doctor's active_backend)

Twitter Notice: Cookies saved via `agent-reach configure twitter-cookies` are only used by
`doctor` to verify whether the configuration is complete; `doctor` does not execute `twitter status` nor does it configure the current
Shell. Before running `twitter` directly, `TWITTER_AUTH_TOKEN` and `TWITTER_CT0` must be explicitly provided in the child process environment, without exposing their values in logs or command echos.

Xiaohongshu Notice: Agent Reach does not log in for users, nor does it read browser cookies. OpenCLI only uses
Chrome sessions that already exist and are explicitly controlled by the user; when no existing session is available, do not log in automatically, use
Cookie-Editor manual export to configure xiaohongshu-mcp / legacy tools instead.

```bash
# Twitter search (twitter-cli is preferred; for failure retry chain see social.md)
twitter search "query" -n 10

# Reddit (no zero-config path: OpenCLI or rdt-cli, login required)
opencli reddit search "query" -f yaml   # desktop
rdt search "query" --limit 10            # legacy/server

# Xiaohongshu (OpenCLI preferred on desktop)
opencli xiaohongshu search "query" -f yaml

# Facebook / Instagram (Desktop OpenCLI, reusing browser login session)
opencli facebook search "query" -f yaml
opencli facebook groups -f yaml
opencli instagram search "query" -f yaml       # search users
opencli instagram user USERNAME -f yaml        # read recent posts of specified user
```

## Environment Check

```bash
# Check available channels and the currently active backend for each platform
agent-reach doctor --json
```

## Workspace Rules

**Do not create files in the agent workspace.** Use `/tmp/` for temporary output and `~/.agent-reach/` for persistent data.

## Detailed Documentation

Read the corresponding detailed documentation based on user needs:

- [Search Tools](references/search.md) — Exa AI Search
- [Social Media](references/social.md) — Xiaohongshu, Twitter, Bilibili, V2EX, Reddit, Facebook, Instagram (multi-backend / login command groups)
- [Careers & Recruitment](references/career.md) — LinkedIn
- [Development Tools](references/dev.md) — GitHub CLI
- [Web Page Reading](references/web.md) — Jina Reader, RSS
- [Video & Podcasts](references/video.md) — YouTube, Bilibili, Xiaoyuzhou

## Configure Channels

If a channel requires configuration, obtain the installation guide:
https://raw.githubusercontent.com/Panniantong/agent-reach/main/docs/install.md

Users only need to provide cookies, and the remaining configuration is completed by the agent.
