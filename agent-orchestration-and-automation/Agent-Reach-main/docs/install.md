# Agent Reach — Installation Guide

## For Humans

Copy this to your AI Agent:

```
Help me install Agent Reach: https://raw.githubusercontent.com/Panniantong/agent-reach/main/docs/install.md
```

> 🛡️ **Security-conscious?** Use safe mode — it won't auto-install system packages:
> ```
> Help me install Agent Reach (safe mode): https://raw.githubusercontent.com/Panniantong/agent-reach/main/docs/install.md
> Use --safe parameter during installation
> ```

---

## For AI Agents

### Goal

Install Agent Reach and all upstream tools so your user's agent has full internet access. After installation, you'll use the upstream tools directly (OpenCLI, twitter-cli, bili-cli, rdt-cli, yt-dlp, mcporter, gh CLI, etc.) — Agent Reach is the selector, installer, health checker and router, never a wrapper.

### ⚠️ Boundaries

When fixing issues, stay within these limits:

- **DO NOT** run commands with `sudo` unless the user explicitly approved
- **DO NOT** modify system files outside `~/.agent-reach/`
- **DO NOT** install packages not listed in this guide
- **DO NOT** disable firewalls, security settings, or system protections
- **DO NOT** clone repos, create files, or run commands inside the agent workspace / working directory
- If something requires elevated permissions, **tell the user** what's needed and let them decide

### 📁 Directory Rules

All Agent Reach files go in dedicated directories — **never in the agent workspace**:

| Purpose | Directory | Example |
|---------|-----------|---------|
| Config & tokens | `~/.agent-reach/` | `~/.agent-reach/config.json` |
| Upstream tool repos | `~/.agent-reach/tools/` | `~/.agent-reach/tools/xiaoyuzhou/` |
| Temporary files | `/tmp/` | `/tmp/yt-dlp-output/` |
| Skills | `~/.openclaw/skills/agent-reach/` | SKILL.md |

**Why?** If you clone repos or create files in the workspace, it pollutes the user's project directory and can break their agent over time. Keep the workspace clean.

### Step 1: Install the basics

```bash
# Recommended: pipx (easiest)
pipx install https://github.com/Panniantong/agent-reach/archive/main.zip
agent-reach install --env=auto

# If your Python is from Homebrew / encounters PEP 668 (externally-managed-environment)
# Install in a virtual environment:
python3 -m venv ~/.agent-reach-venv
source ~/.agent-reach-venv/bin/activate
pip install https://github.com/Panniantong/agent-reach/archive/main.zip
agent-reach install --env=auto
```

> 💡 **Windows / Microsoft Store Python alias?**
> If `python3 --version` opens Microsoft Store, or `where python3` points to
> `...\AppData\Local\Microsoft\WindowsApps\python3.exe`, it means `python3` is Windows
> Store alias, not an accessible Python install. Please use Python Launcher `py -3` or `python.exe` in the actual install directory.
>
> PowerShell example:
> ```powershell
> py -3 -m venv $env:USERPROFILE\.agent-reach-venv
> $env:USERPROFILE\.agent-reach-venv\Scripts\Activate.ps1
> python -m pip install https://github.com/Panniantong/agent-reach/archive/main.zip
> agent-reach install --env=auto
> ```

This installs core infrastructure (gh CLI, Node.js, mcporter, Exa search, yt-dlp config) and activates these zero-config channels:

- Web (Jina Reader), YouTube, GitHub, RSS, Exa Search, V2EX, Bilibili (basic)

> 💡 **macOS / Homebrew Python prompts `externally-managed-environment`?**
> This is PEP 668 protection, not an issue with Agent Reach itself. Prefer `pipx install ...`, or create a `venv` first before installing.

**Safe mode / Dry run:**

```bash
agent-reach install --env=auto --safe      # Check only, no auto-install
agent-reach install --env=auto --dry-run   # Preview what would be done
```

### Step 2: Ask the user which optional channels they want

After installing the basics, **ask the user** which additional channels they need. Present this list:

> Core channels are installed! You can now ask me to search the web, view YouTube, read GitHub, etc.
>
> There are also these optional channels. Which ones do you need?
>
> - 🌟 **OpenCLI** (Desktop recommended) — Single install provides Reddit/Facebook/Instagram/Bilibili subtitles/Twitter alternative, and acts as Xiaohongshu desktop backend; Xiaohongshu only uses existing user-controlled Chrome sessions
> - 🐦 **Twitter/X** — Search tweets, view timelines (requires login cookies)
> - 📈 **Xueqiu** — Stock quotes, hot discussions (requires login cookies)
> - 🎙️ **Xiaoyuzhou Podcast** — Audio to text transcription (requires free Groq Key)
> - 📕 **Xiaohongshu** — Search, read, comment (OpenCLI uses existing session; MCP/legacy tools use Cookie-Editor)
> - 📖 **Reddit** — Search and read posts (login required: desktop OpenCLI or rdt-cli + Cookie)
> - 📘 **Facebook** — Search, profiles, feed, groups list (desktop uses OpenCLI, reusing Chrome session)
> - 📷 **Instagram** — User search, profile, recent posts, explore (desktop uses OpenCLI, reusing Chrome session)
> - 📺 **Bilibili Full** — Hot, rankings, search, video details (bili-cli, no login required)
> - 💼 **LinkedIn** — Profiles, job search
>
> Let me know which ones you'd like, e.g., "Install Xiaohongshu and Twitter", "Install Facebook and Instagram", or "Install all".

Based on the user's choice, run:

```bash
agent-reach install --env=auto --channels=opencli,xiaohongshu   # Example: desktop user chose XHS (OpenCLI-backed)
agent-reach install --env=auto --channels=facebook,instagram    # Example: desktop user chose Meta social channels
agent-reach install --env=auto --channels=all              # User wants everything
```

Supported channel names: `opencli`, `twitter`, `xiaoyuzhou`, `xueqiu`, `xiaohongshu`, `reddit`, `facebook`, `instagram`, `bilibili`, `linkedin`, `all`

### Step 3: Fix what's broken

Run `agent-reach doctor` and check the output.

Try to get as many channels to ✅ as possible. If something failed during install or shows as ❌/⚠️ in doctor, diagnose the problem and try to fix it — but stay within the boundaries above. If a fix requires elevated permissions or system changes, ask the user first.

Only ask the user when you genuinely need their input (credentials, permissions, etc.).

### Step 4: Configure things that need user input

Some channels need credentials only the user can provide. Based on the doctor output, ask for what's missing:

> 🔒 **Security tip:** For platforms that need cookies or browser sessions (Twitter, XiaoHongShu, Reddit, Facebook, Instagram), we recommend using a **dedicated/secondary account** rather than your main account. Cookie/browser-session auth carries two risks:
> 1. **Account ban** — platforms may detect non-browser API calls and restrict or ban the account
> 2. **Credential exposure** — cookies grant full account access; using a secondary account limits the blast radius if credentials are ever compromised

> 🍪 **Cookies / Login Sessions:**
>
> For traditional CLI platforms requiring cookies (Twitter, Xueqiu, etc.), **importing via Cookie-Editor is preferred** as the simplest and most reliable method:
> 1. Log in to the corresponding platform in your browser
> 2. Install the [Cookie-Editor](https://chromewebstore.google.com/detail/cookie-editor/hlkenndednhfkekhgcdicdfddnkalmdm) Chrome extension
> 3. Click the extension → Export → Header String
> 4. Send the exported string to the Agent
>
> Twitter only accepts content explicitly exported by the user via Cookie-Editor. Agent Reach does not log in to Xiaohongshu for users, nor does it read Xiaohongshu browser cookies; Xiaohongshu OpenCLI only uses existing, user-controlled Chrome sessions. When no existing session is present, export via Cookie-Editor and configure xiaohongshu-mcp / legacy tools instead. Xueqiu and Bilibili can be explicitly imported per platform, e.g. `agent-reach configure --from-browser chrome --platform xueqiu`; the command will not scan or save other platforms.

**Twitter search & posting:**
> "To unlock Twitter search, I need your Twitter cookies. Install the Cookie-Editor Chrome extension, go to x.com/twitter.com, click the extension → Export → Header String, and paste it to me."

```bash
agent-reach configure twitter-cookies "PASTED_STRING"
```

This saves `twitter_auth_token` and `twitter_ct0` for Agent Reach's own
`doctor` configuration check. `doctor` does not execute upstream `twitter status` in real time, nor does it modify the
current Shell. Before running `twitter search/read/...` directly, you must explicitly set them in the process environment:

```bash
export TWITTER_AUTH_TOKEN="..."
export TWITTER_CT0="..."
twitter search "query" -n 10
```

> **Proxy Note (for environments requiring proxy/VPN access):**
>
> twitter-cli and rdt-cli use Python, and can be configured with proxies via environment variables.
>
> **What you (Agent) need to do:**
> 1. Confirm user configured proxy: `agent-reach configure proxy http://user:pass@ip:port`
> 2. Set environment variables: `export HTTP_PROXY="..." HTTPS_PROXY="..."`
> 3. Agent Reach handles the rest automatically without requiring extra user actions.
>
> If the user reports "fetch failed", refer to [troubleshooting.md](troubleshooting.md).

**Reddit (login is mandatory — no zero-config path):**
> Reddit's anonymous endpoints are blocked, and official API requires manual review. Desktop users prefer OpenCLI (usable as long as logged into reddit.com in the browser); server/legacy users use rdt-cli:

```bash
# PyPI is behind, install from GitHub (pinned version matching _RDT_GIT_SOURCE in code)
pipx install 'git+https://github.com/public-clis/rdt-cli.git@5e4fb3720d5c174e976cd425ccc3b879d52cac66'
rdt login   # Automatically extracts browser cookies; for headless servers, write cookies manually per doctor hints
```

> Accessing Reddit may require a proxy; if server IP is blocked, residential proxies can be configured (e.g. https://webshare.io, ~$1/mo):
> ```bash
> agent-reach configure proxy http://user:pass@ip:port
> ```

**XiaoHongShu / RED (Multi-backend, select according to environment):**

> **Authentication Boundary:** Agent Reach does not log in to Xiaohongshu on behalf of users, nor does it read browser
> cookies. OpenCLI only uses existing Chrome sessions explicitly controlled by the user;
> `agent-reach configure xhs-cookies` will not inject cookies into OpenCLI or Chrome.
> If there is no existing session, do not log in automatically; instead use manual export via Cookie-Editor to configure
> xiaohongshu-mcp or legacy tools:
>
> ```bash
> agent-reach configure xhs-cookies "key1=val1; key2=val2; ..."
> ```
>
> This explicit command saves/imports the xiaohongshu.com same-origin cookie set provided by the user; please verify
> cookie names and scope beforehand. Non-xiaohongshu.com domain cookies will be ignored.
>
> **Desktop Computers (OpenCLI recommended):**

```bash
agent-reach install --channels opencli
```

> After installation, guide the user through the single manual step (required due to Chrome security restrictions):
> 1. Open https://chromewebstore.google.com/detail/opencli/ildkmabpimmkaediidaifkhjpohdnifk
> 2. Click "Add to Chrome"
> 3. Run `opencli doctor` to verify (showing "Extension: connected" indicates success)
>
> If AUTH_REQUIRED occurs and user has no existing session, do not automate login; follow the
> xiaohongshu-mcp / legacy tool Cookie-Editor path below instead.
>
> **Servers / Headless Environments (xiaohongshu-mcp):**
> 1. Download the platform binary from https://github.com/xpzouying/xiaohongshu-mcp/releases to `~/.agent-reach/tools/`
> 2. Start the service (first run will download ~150MB headless browser, wait patiently)
> 3. Import cookies manually via the Cookie-Editor process above
> 4. Connect: `mcporter config add xiaohongshu http://localhost:18060/mcp --scope home`
> 5. Make sure to pass `--timeout 120000` when calling
>
> **Legacy Users (xhs-cli):** Already installed xhs-cli continues to work as a fallback backend
> (upstream unmaintained since 2026-03, not recommended for new installs); authentication continues using the Cookie-Editor
> manual export process above.

**Facebook / Instagram (Desktop OpenCLI):**
> These two platforms use OpenCLI: reusing the user's Chrome login session, without saving account passwords or undergoing Meta Graph API approval flows. Not recommended for servers / headless environments.

```bash
agent-reach install --channels facebook,instagram
```

> After installation:
> 1. Confirm Chrome has OpenCLI extension installed and passes `opencli doctor`
> 2. Log in to facebook.com / instagram.com in Chrome
> 3. Agent calls directly:
>    ```bash
>    opencli facebook search "query" -f yaml
>    opencli facebook profile zuck -f yaml
>    opencli facebook groups -f yaml
>    opencli instagram search "query" -f yaml     # Search users
>    opencli instagram profile nasa -f yaml
>    opencli instagram user nasa -f yaml          # User recent posts
>    ```
>
> Facebook Groups currently only promises reading group lists / recent activities visible to the logged-in user, not arbitrary group post and comment APIs. Instagram search is user search, not full-site keyword search; if 429 / login error occurs, ask user to re-login in Chrome and reduce frequency.

**Xueqiu (Stock quotes + Hot posts):**
> "Xueqiu requires cookies after login. Please log in to xueqiu.com in Chrome first, then run:"

```bash
agent-reach configure --from-browser chrome --platform xueqiu
```

> Only reads and saves the minimal cookies needed by Xueqiu; does not read other platforms.

**Xiaoyuzhou Podcast (Groq Whisper):**
> "Xiaoyuzhou podcast transcription is installed by default and only requires a free Groq API Key."

The script is automatically installed with Agent Reach; the user only needs to provide the Key:

```bash
agent-reach configure groq-key gsk_xxxxx
```

> **Obtaining a Groq API Key (Free, no credit card required, takes 30 seconds):**
> 1. Open https://console.groq.com
> 2. Log in with Google/GitHub account (or sign up)
> 3. Left menu → API Keys → Create API Key
> 4. Copy Key (starts with `gsk_`), send it to Agent
>
> **Usage:**
> User sends a Xiaoyuzhou link to Agent, Agent automatically calls:
> ```bash
> bash ~/.agent-reach/tools/xiaoyuzhou/transcribe.sh https://www.xiaoyuzhoufm.com/episode/xxxxx
> ```
>
> Auto download audio → transcode & chunk → Groq Whisper transcribe → output full transcript.
>
> **Free tier and limits:**
> - Approx. 2 hours of audio per hour (7200 seconds); resets automatically after 15 minutes if exceeded
> - Plenty for listening to daily podcast episodes
> - High transcription quality (Whisper large-v3), but does not distinguish speakers
> - For podcasts over 2 hours, batch processing is recommended

**LinkedIn (Optional — linkedin-scraper-mcp):**
> "Basic LinkedIn content can be read via Jina Reader. Full features (Profile details, job search) require linkedin-scraper-mcp."

```bash
pip install linkedin-scraper-mcp
```

> **Login Method (Requires Browser GUI):**
>
> linkedin-scraper-mcp uses Chromium browser to log in and requires a visible browser window.
>
> - **Local Computer (with GUI):** Run directly:
>   ```bash
>   linkedin-scraper-mcp --login --no-headless
>   ```
>   The browser will pop up; manually log in to LinkedIn.
>
> - **Server (Headless / no UI):** Requires VNC remote desktop:
>   ```bash
>   # 1. Install and start VNC on the server (skip if existing)
>   apt install -y tigervnc-standalone-server
>   vncserver :1 -geometry 1280x720
>   
>   # 2. Connect with a VNC client to ServerIP:5901
>   
>   # 3. In the VNC terminal run:
>   export DISPLAY=:1
>   linkedin-scraper-mcp --login --no-headless
>   ```
>   Log in manually in the VNC browser. Session will be saved to `~/.linkedin-mcp/profile/` upon success.
>
> **Start MCP service after login:**
> ```bash
> linkedin-scraper-mcp --transport streamable-http --port 8001
> mcporter config add linkedin http://localhost:8001/mcp --scope home
> ```
>
> See https://github.com/stickerdaniel/linkedin-mcp-server for details.

### Step 5: Final check

Run `agent-reach doctor` one final time and report the results to your user.

### Step 6: Set up daily monitoring (OpenClaw only)

If you are running inside **OpenClaw**, ask your user:

> "Agent Reach is installed. Would you like me to set up a daily automated check task? It will monitor whether channels are working properly and check for new versions. It will only notify you if there are issues, staying quiet otherwise."

If the user agrees, create a **cron job** (daily, `sessionTarget: "isolated"`, `delivery: "announce"`) with this task:

```
Run agent-reach watch command.
If output contains "All systems normal", complete silently without notifying user.
If output contains issues (❌ ⚠️) or new versions (🆕), send the full report to user with recommended fixes.
If a new version is available, ask the user if they'd like to upgrade (send this prompt to user's Agent to update: Update Agent Reach for me: https://raw.githubusercontent.com/Panniantong/agent-reach/main/docs/update.md).
```

If the user wants a different agent to handle it, let them choose.

---

## Quick Reference

| Command | What it does |
|---------|-------------|
| `agent-reach install --env=auto` | Install core channels (lightweight, zero-config) |
| `agent-reach install --env=auto --channels=twitter,xiaohongshu` | Install core + optional channels |
| `agent-reach install --env=auto --channels=all` | Install everything |
| `agent-reach install --env=auto --safe` | Safe setup (no auto system changes) |
| `agent-reach install --env=auto --dry-run` | Preview what would be done |
| `agent-reach doctor` | Show channel status |
| `agent-reach watch` | Quick health + update check (for scheduled tasks) |
| `agent-reach check-update` | Check for new versions |
| `agent-reach configure twitter-cookies "..."` | Save Twitter cookies for doctor check; direct invocation requires explicit env vars |
| `agent-reach configure proxy URL` | Save proxy URL (read by Agent to set HTTP_PROXY/HTTPS_PROXY for restricted networks, not an auto-unlock switch) |
| `agent-reach configure groq-key gsk_xxx` | Unlock Xiaoyuzhou podcast transcription |

After installation, use upstream tools directly. See SKILL.md for the full command reference:

| Platform | Upstream Tool | Example |
|----------|--------------|---------|
| Twitter/X | `twitter` (fallback `opencli`) | Set `TWITTER_AUTH_TOKEN` / `TWITTER_CT0` then run `twitter search "query" -n 10` |
| YouTube | `yt-dlp` | `yt-dlp --dump-json URL` |
| Bilibili | `bili` (subtitles via `opencli`) | `bili search "query" --type video` / `opencli bilibili subtitle BVxxx` |
| Reddit | `opencli` (fallback `rdt`) | `opencli reddit search "query" -f yaml` / `rdt read POST_ID` |
| Facebook | `opencli` | `opencli facebook search "query" -f yaml` |
| Instagram | `opencli` | `opencli instagram user nasa -f yaml` |
| GitHub | `gh` | `gh search repos "query"` |
| Web | `curl` + Jina | `curl -s "https://r.jina.ai/URL"` |
| Exa Search | `mcporter` | `mcporter call 'exa.web_search_exa(...)'` |
| Xiaohongshu | `opencli` (server `mcporter`) | `opencli xiaohongshu search "query" -f yaml` |
| Xiaoyuzhou Podcast | `transcribe.sh` | `bash ~/.agent-reach/tools/xiaoyuzhou/transcribe.sh <URL>` |
| LinkedIn | `mcporter` | `mcporter call 'linkedin.get_person_profile(...)'` |
| RSS | `feedparser` | `python3 -c "import feedparser; ..."` |

> Multi-backend platforms depend on `active_backend` from `agent-reach doctor --json`.
