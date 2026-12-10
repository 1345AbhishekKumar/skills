# Search Tools

Exa AI Search Engine.

## Exa AI Search

High quality AI search engine, especially skilled in technical and code search.

```bash
mcporter call 'exa.web_search_exa(query: "query", numResults: 5)'
mcporter call 'exa.get_code_context_exa(query: "code question", tokensNum: 3000)'
```

### Use Cases

| Scenario | Parameters |
|----------|------------|
| Web Search | `web_search_exa(query: "...", numResults: 5)` |
| Code Search | `get_code_context_exa(query: "...", tokensNum: 3000)` |

### Features

- Strong at English content and technical documentation
- Supports code context search
- High result quality

## Comparison with Other Search Tools

| Tool | Source | Use Case |
|------|--------|----------|
| Exa | agent-reach | English / Technical / Code search |
| Zhipu Search | my-mcp-tools | Chinese search |
| GitHub Search | agent-reach (dev.md) | Repository / Code search |
