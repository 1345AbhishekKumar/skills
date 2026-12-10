# Reddit Configuration Guide

## Feature Description

Reddit blocks almost all direct non-browser access (including datacenters and ISP proxy IPs), returning HTTP 403 on JSON APIs.

Agent Reach achieves Reddit search and reading capabilities via **rdt-cli**:
- **Search**: `rdt search "keyword"`
- **Read full post + comments**: `rdt read POST_ID`

Free, no proxy required, no API Key needed. Requires login authentication (`rdt login`, which extracts cookies from browser).

## Steps the Agent Can Perform Automatically

1. Check if rdt-cli is available:
```bash
which rdt && echo "installed" || echo "not installed"
```

2. If not installed, install automatically (PyPI version temporarily behind, install latest from GitHub):
```bash
pipx install 'git+https://github.com/public-clis/rdt-cli.git'
```

Or one-click install:
```bash
agent-reach install --env=auto --channels=reddit
```

## Usage Examples

Search Reddit content:
```bash
rdt search "python best practices" -n 5
```

Read full post and comments:
```bash
rdt read POST_ID
```

## Steps Requiring User Action

None. rdt-cli is installed automatically via `agent-reach install --env=auto`.

## Fallback: Exa Search

If you have already configured Exa (via mcporter), you can also search Reddit content through Exa:

```bash
mcporter call 'exa.web_search_exa(query: "python best practices", numResults: 5, includeDomains: ["reddit.com"])'
```

rdt-cli is the currently recommended solution and can be used without additional configuration.
