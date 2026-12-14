# Installing the Comps MCP server

Comps is a hosted (remote) MCP server. Nothing to install or build: add the URL to the client's MCP settings.

- URL: `https://swanum.com/comps/mcp`
- Transport: Streamable HTTP
- Authentication: none needed. Without a key, answers give the number of sales and the lowest–highest price.
  For the full figures (median, time to sell, every sale, country comparison), get a free key at
  https://swanum.com/comps/signup?ref=github and use `https://swanum.com/comps/mcp?key=YOUR_KEY` as the URL.

Cline (`cline_mcp_settings.json`):

```json
{
  "mcpServers": {
    "comps": {
      "type": "streamableHttp",
      "url": "https://swanum.com/comps/mcp"
    }
  }
}
```

Other clients (Claude Desktop, Cursor, VS Code):

```json
{"mcpServers": {"comps": {"url": "https://swanum.com/comps/mcp"}}}
```

Tools: `vinted_sold_prices` (one country) and `vinted_compare_countries` (the same item across UK, FR, DE, IT, ES, NL, PL).
To check it works, ask: "What did a Levi's 501 sell for on Vinted UK?"
