# Troubleshooting Guide

## Xueqiu: API Returns 400

**Symptom:** `agent-reach doctor` shows Xueqiu ⚠️, reporting `HTTP Error 400`

**Cause:** Xueqiu API requires login cookies and cannot be accessed anonymously.

**Solution:** Log in to xueqiu.com in Chrome, then run:

```bash
agent-reach configure --from-browser chrome --platform xueqiu
```

Run `agent-reach doctor` again to verify recovery ✅. Re-run whenever cookies expire.

---

## Twitter/X: twitter-cli Connection Failed

**Symptom:** `twitter search` or other commands return an error

**Cause:** twitter-cli requires `TWITTER_AUTH_TOKEN` and `TWITTER_CT0`
environment variables to access the Twitter API. Values saved by
`agent-reach configure twitter-cookies` are only used by doctor to verify whether the configuration is complete; doctor does not execute upstream authentication, nor does it configure the current
Shell. If your network environment requires a proxy to access x.com, a proxy must also be configured.

**Solutions:**

### Option 1: Set Environment Variable Proxies

```bash
export TWITTER_AUTH_TOKEN="..."
export TWITTER_CT0="..."
export HTTP_PROXY="http://user:pass@host:port"
export HTTPS_PROXY="http://user:pass@host:port"
twitter search "test" -n 1
```

### Option 2: Use Global Proxy Tools

Let a proxy tool handle all network traffic so twitter-cli requests go through the proxy:

```bash
# macOS — ClashX / Surge with "Enhanced Mode"
# Linux — proxychains or tun2socks
proxychains twitter search "test" -n 1
```

### Option 3: Use Exa Search Alternative Instead of twitter-cli

When twitter-cli is unavailable, search Twitter content directly with Exa:

```bash
mcporter call 'exa.web_search_exa(query: "site:x.com search_term", numResults: 5)'
```

### Option 4: Check Authentication

```bash
twitter check
```

> If "Missing credentials" is returned, `TWITTER_AUTH_TOKEN` and `TWITTER_CT0` must be set in the process environment executing the command.
>
> **Fallback:** If you have installed bird CLI (`npm install -g @steipete/bird`), it will also work properly. Agent Reach automatically detects installed tools.
