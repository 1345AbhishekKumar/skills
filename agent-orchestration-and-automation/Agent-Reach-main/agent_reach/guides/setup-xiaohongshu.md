# Xiaohongshu Configuration Guide

## Feature Description
Read and search Xiaohongshu (RED) notes. Desktop preferably uses OpenCLI, while servers use
[xiaohongshu-mcp](https://github.com/xpzouying/xiaohongshu-mcp);
xhs-cli serves only as a legacy alternative for users who already have it installed.

## Prerequisites
- OpenCLI: An existing and explicitly user-controlled Chrome Xiaohongshu session
- xiaohongshu-mcp / legacy tools: Cookie-Editor browser extension

## Authentication Boundary

Agent Reach does not perform Xiaohongshu logins on behalf of users, nor does it read browser cookies.

OpenCLI only uses Chrome sessions that already exist and are explicitly controlled by the user.
`agent-reach configure xhs-cookies` will not inject cookies into OpenCLI or Chrome.
If there is no existing session, do not log in automatically; instead use manual export via Cookie-Editor to configure
xiaohongshu-mcp or legacy tools:

1. Install the [Cookie-Editor](https://chromewebstore.google.com/detail/cookie-editor/hlkenndednhfkekhgcdicdfddnkalmdm) extension in Chrome
2. Prepare the session to export on xiaohongshu.com
3. Click the Cookie-Editor icon → Export → Header String
4. Send the exported string to the Agent, and run:

```bash
agent-reach configure xhs-cookies "Exported Cookie Header String"
agent-reach doctor
```

This explicit command will save/import the xiaohongshu.com same-origin cookie set provided by the user; please
confirm cookie names and scope before executing. Non-xiaohongshu.com domain cookies will be ignored.

If the xiaohongshu-mcp container is running, the configuration command will import cookies into the container; otherwise it will write to
an owner-only local file and print subsequent manual import instructions.

## Usage Examples

Select commands according to `active_backend` in `agent-reach doctor --json`. Example using legacy xhs-cli:

Search notes:
```bash
xhs search "keyword"
```

Read note details:
```bash
xhs read NOTE_ID
```

View comments:
```bash
xhs comments NOTE_ID
```

## Frequently Asked Questions

**Q: Cookie expired?**
A: Re-export manually via Cookie-Editor, then run
`agent-reach configure xhs-cookies "New Cookie Header String"`.

**Q: Xiaohongshu flags IP risk?**
A: Residential proxies are recommended: `export HTTP_PROXY="http://user:pass@ip:port"`.

**Q: xhs-cli is not supported on my system?**
A: Ensure Python 3.10+ and pipx are installed. Run `pipx install xiaohongshu-cli`.

## Server Solution: Docker MCP

If you are already using the [xiaohongshu-mcp](https://github.com/xpzouying/xiaohongshu-mcp) Docker solution, it also works:

```bash
docker run -d \
  --name xiaohongshu-mcp \
  -p 18060:18060 \
  xpzouying/xiaohongshu-mcp

mcporter config add xiaohongshu http://localhost:18060/mcp --scope home
```

This server backend uses the same Cookie-Editor manual export process described above.
