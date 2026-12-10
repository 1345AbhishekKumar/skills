# Social Media & Communities

Xiaohongshu, Twitter/X, Bilibili, V2EX, Reddit, Facebook, Instagram.

## Xiaohongshu / RED (Multi-Backend)

Xiaohongshu has three backends. **First run `agent-reach doctor --json` to see which `active_backend` is configured for xiaohongshu**, then use the corresponding command group.

### Backend A: OpenCLI (Desktop Preferred)

```bash
# Search notes
opencli xiaohongshu search "query" -f yaml

# Read note content + engagement data (use full URL from search results, including xsec_token)
opencli xiaohongshu note "NOTE_URL" -f yaml

# Comments (supports nested sub-comments)
opencli xiaohongshu comments NOTE_ID -f yaml

# Homepage recommended feed
opencli xiaohongshu feed -f yaml

# Public notes from user profile
opencli xiaohongshu user USER_ID -f yaml
```

> Requires Chrome to be open with the OpenCLI extension installed. OpenCLI only uses
> Chrome sessions that already exist and are explicitly controlled by the user; Agent Reach
> does not log in on behalf of the user, nor does it read browser cookies.
> `agent-reach configure xhs-cookies` will not inject cookies into OpenCLI.
> If no existing session exists, do not log in automatically; switch to Backend B/C instead,
> and follow the corresponding Cookie-Editor manual export setup process.

### Backend B: xiaohongshu-mcp (Server Scenarios)

```bash
# Prompt user to export manually using Cookie-Editor before authentication, then import explicitly
agent-reach configure xhs-cookies "Exported Cookie Header String"

# Read-only check of current status
mcporter call 'xiaohongshu.check_login_status()' --timeout 120000

# Search
mcporter call 'xiaohongshu.search_feeds(keyword: "query")' --timeout 120000

# Note details + comments (get feed_id and xsec_token from search results)
mcporter call 'xiaohongshu.get_feed_detail(feed_id: "...", xsec_token: "...")' --timeout 120000
```

> The first call will automatically download a ~150MB headless browser, so make sure to include `--timeout 120000`.
> Authentication only uses manual export via Cookie-Editor; run `check_login_status` after importing.
> This explicit command will save/import the xiaohongshu.com same-origin cookie set provided by the user, and the user
> should confirm the scope; cookies for non-xiaohongshu.com domains will be ignored.

### Backend C: xhs-cli (Legacy Fallback, upstream unmaintained since 2026-03)

```bash
xhs search "query"          # Search
xhs read NOTE_ID_OR_URL     # Read note (must use URL/ID from search results, cannot use bare note_id)
xhs comments NOTE_ID_OR_URL # Comments
xhs hot                     # Hot / Trending
xhs feed                    # Recommended feed
```

> Known instability: `xhs user` / `xhs user-posts` / `xhs favorites` may return API errors (upstream abandoned with no fixes). Newly installed users are advised to use Backend A/B directly.

### General Notes & Considerations

> **Authentication Boundary**: Agent Reach must not perform Xiaohongshu logins on behalf of users, nor read browser
> cookies. OpenCLI can only use Chrome sessions already existing and explicitly controlled by the user;
> xiaohongshu-mcp / legacy tools use manual export via Cookie-Editor.
>
> **xsec_token Restriction**: Xiaohongshu enforces an xsec_token mechanism, **cannot read directly with a bare note_id**. Correct workflow: First search/feed to obtain results, then read using the complete URL/ID from the results. This applies across all three backends.
>
> **Rate Limiting**: High-frequency requests (batch searching, deep comment pagination) will trigger CAPTCHAs, which are platform restrictions that cannot be bypassed. Keep an interval of 2-3 seconds between requests.
>
> **Write Operations (Posting / Commenting / Liking)**: Read-only is recommended. xhs-cli v0.6.x write operations may return 406 due to signature issues.

## Twitter/X (twitter-cli)

### Authentication Prerequisites

Cookies saved via `agent-reach configure twitter-cookies "..."` are only used by
`agent-reach doctor` to check if explicit credentials are present. `doctor` does not execute upstream
`twitter status`, nor does it configure the current Shell. Before running any `twitter` commands below,
you must explicitly provide them in the same Shell or child process environment:

```bash
export TWITTER_AUTH_TOKEN="..."
export TWITTER_CT0="..."
```

### Stable Commands

```bash
# Home timeline (most stable)
twitter feed -n 20

# Read single tweet (including replies)
twitter tweet URL_OR_ID

# Read long-form post / X Article
twitter article URL_OR_ID

# User timeline
twitter user-posts @username -n 20

# User profile
twitter user @username
```

### Potentially Unstable Commands

```bash
# Search tweets (Twitter frequently changes GraphQL endpoints, may 404)
twitter search "query" -n 10

# Likes (post-2024 only own likes are visible due to platform restrictions)
twitter likes
```

### Search Failure Retry Chain (Execute in order, stop on success)

1. Retry once directly (transient failures are common): `twitter search "query" -n 10`
2. Upgrade and retry: `pipx upgrade twitter-cli && twitter search "query" -n 10`
3. Fallback to OpenCLI (desktop, reusing browser login session): `opencli twitter search "query" -f yaml`
4. If neither works, bypass using stable commands like `twitter feed` / `twitter user-posts @somebody`

### Important Notes

> **Installation**: `pipx install twitter-cli` (ensure v0.8.5+)
>
> **Authentication**: Only use Cookie-Editor manual export, then explicitly set environment variables
> `TWITTER_AUTH_TOKEN` + `TWITTER_CT0`; do not rely on automated browser reading.
>
> **IP Risk Control**: Do not make frequent calls from VPS / datacenter IPs, especially for followers/following, as there is a risk of account suspension. Use residential proxies or local environments.
>
> **OpenCLI Fallback**: If OpenCLI is installed on desktop, the full suite `opencli twitter search/article/user-posts -f yaml` is available (browser login session, no cookie environment variables needed).
>
> **Output Format**: `--yaml` or `--json` is recommended for structured output, which is more friendly for AI agents.

## Bilibili

> ⚠️ **Do NOT use yt-dlp to read Bilibili** (risk control fully blocks with 412, confirmed unresolvable). Use bili-cli / OpenCLI instead.

```bash
# Search / Hot / Video Details (bili-cli, read-only without login)
bili search "query" --type video -n 5
bili hot -n 10
bili video BVxxx

# Subtitles (OpenCLI, requires desktop Chrome)
opencli bilibili subtitle BVxxx
```

> For detailed commands (audio transcription, direct API fallback), see [references/video.md](video.md).

## V2EX (Public API)

No authentication required; calls public APIs directly.

### Hot Topics

```bash
curl -s "https://www.v2ex.com/api/topics/hot.json" -H "User-Agent: agent-reach/1.0"
```

### Node Topics

```bash
# node_name e.g.: python, tech, jobs, qna, programmers
curl -s "https://www.v2ex.com/api/topics/show.json?node_name=python&page=1" -H "User-Agent: agent-reach/1.0"
```

### Topic Details

```bash
# topic_id retrieved from URL, e.g. https://www.v2ex.com/t/1234567
curl -s "https://www.v2ex.com/api/topics/show.json?id=TOPIC_ID" -H "User-Agent: agent-reach/1.0"
```

### Topic Replies

```bash
curl -s "https://www.v2ex.com/api/replies/show.json?topic_id=TOPIC_ID&page=1" -H "User-Agent: agent-reach/1.0"
```

### Member Profile

```bash
curl -s "https://www.v2ex.com/api/members/show.json?username=USERNAME" -H "User-Agent: agent-reach/1.0"
```

### Python Usage Example

```python
from agent_reach.channels.v2ex import V2EXChannel

ch = V2EXChannel()

# Get hot topics
topics = ch.get_hot_topics(limit=10)
for t in topics:
    print(f"[{t['node_title']}] {t['title']} ({t['replies']} replies)")

# Get node topics
node_topics = ch.get_node_topics("python", limit=5)

# Get topic details + replies
topic = ch.get_topic(1234567)
print(topic["title"], "—", topic["author"])

# Get user info
user = ch.get_user("Livid")
```

> **Node List**: https://www.v2ex.com/planes

## Reddit (Multi-Backend, Login Required)

**Reddit has NO zero-config path**: Anonymous `.json` endpoints have been blocked (403), and official API manual approval rarely gets granted since 2025-11. Both backends rely on login state; run `agent-reach doctor --json` first to check reddit's `active_backend`. Mainland China access requires a proxy.

### Backend A: OpenCLI (Desktop Preferred, reusing browser login session)

```bash
# Search posts
opencli reddit search "query" -f yaml

# Read full post + comments
opencli reddit read POST_ID -f yaml

# Browse subreddit / Hot / Popular
opencli reddit subreddit LocalLLaMA -f yaml
opencli reddit hot -f yaml
opencli reddit popular -f yaml

# Subreddit metadata (subscriber count, description)
opencli reddit subreddit-info LocalLLaMA -f yaml
```

> Requires Chrome to be open and logged into reddit.com in the browser.

### Backend B: rdt-cli (Legacy / Server Fallback, upstream unmaintained since 2026-03)

```bash
rdt search "query" --limit 10   # Search posts
rdt read POST_ID                # Read full post + comments
rdt sub python --limit 20       # Browse subreddit
rdt popular --limit 10          # Browse popular
rdt all --limit 10              # Browse /r/all
```

> **Installation**: `pipx install 'git+https://github.com/public-clis/rdt-cli.git'` (PyPI version is outdated, install v0.4.2+ from GitHub). Run `rdt login` before searching and reading (manually write cookies when server has no browser, see doctor hints).
> `--yaml` output is recommended, more friendly for AI agents.

### Advanced Option: Official API + PRAW (Only for users with existing credentials)

Users who registered a Reddit script app before 2025-11 (holding client_id/client_secret) can use PRAW via official API (100 QPM free). New applications require manual approval and personal projects are generally not approved; **do not recommend new users take this route**.

## Facebook (OpenCLI, Login Required)

Facebook uses OpenCLI, reusing the facebook.com login state in the user's Chrome. First run `agent-reach doctor --json` to check facebook's `active_backend`, which normally should be `OpenCLI`. Do not recommend Jina/Exa/Graph API as default paths.

```bash
# Search users / profiles / posts
opencli facebook search "query" -f yaml

# User or profile info
opencli facebook profile zuck -f yaml

# Current account News Feed
opencli facebook feed --limit 10 -f yaml

# Groups list / recent activity visible to current account
opencli facebook groups --limit 20 -f yaml
```

> Requires Chrome to be open with OpenCLI extension installed and logged into facebook.com. Facebook Groups currently only promises reading group list / recent activities visible to the current account, not arbitrary group post and comment APIs.

## Instagram (OpenCLI, Login Required)

Instagram uses OpenCLI, reusing the instagram.com login state in the user's Chrome. First run `agent-reach doctor --json` to check instagram's `active_backend`, which normally should be `OpenCLI`. Do not restore instaloader by default; historically cookies/401/429 have been unstable.

```bash
# Search users (not site-wide post keyword search)
opencli instagram search "query" -f yaml

# User profile
opencli instagram profile nasa -f yaml

# User recent posts
opencli instagram user nasa --limit 12 -f yaml

# Explore / Discover
opencli instagram explore --limit 20 -f yaml

# Current account saved posts
opencli instagram saved --limit 20 -f yaml
```

> Requires Chrome to be open with OpenCLI extension installed and logged into instagram.com. `instagram search` searches users; reading posts requires determining username first, then using `instagram user USERNAME`. If 429 / login required occurs, first ask the user to re-login in Chrome and reduce request frequency.
