# Exa Search Configuration Guide

## Feature Description
Exa is an AI semantic search engine. Connected via MCP, **free, no API Key required**. Once configured, it unlocks:
- Web semantic search
- Reddit search (via site:reddit.com)
- Twitter search (via site:x.com)

## Steps the Agent Can Perform Automatically

`agent-reach install --env=auto` will automatically complete the following steps, usually without requiring manual action.

### 1. Install mcporter
```bash
npm install -g mcporter
```

### 2. Register Exa MCP
```bash
mcporter config add exa https://mcp.exa.ai/mcp --scope home
```

### 3. Verification
```bash
agent-reach doctor | grep "Search"
mcporter call 'exa.web_search_exa(query: "test", numResults: 1)'
```

## Steps Requiring User Action

**None.** Exa connects via MCP, free, no registration required, no API Key needed.

If `agent-reach install` did not configure Exa automatically due to network issues, simply run the two commands above manually.

## Frequently Asked Questions

**Q: Is there a search limit?**
A: The MCP endpoint is provided officially by Exa (mcp.exa.ai) and is currently free with no limits. If changes occur in the future, agent-reach will adapt in updates.

**Q: What is mcporter?**
A: A command-line bridge for the Model Context Protocol (MCP) used to call MCP servers. Agent Reach uses it to connect to Exa and Xiaohongshu.
