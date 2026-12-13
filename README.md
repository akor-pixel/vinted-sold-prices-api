# Vinted sold prices API

**What did it actually sell for?** [Comps](https://swanum.com/comps?ref=github) is a hosted REST API
(and MCP server) that returns confirmed *sold* prices from Vinted — not asking prices — as JSON:
median, quartiles, time to sell, sell-through, the individual sales and a country comparison.

- **Markets:** UK, France, Germany, Italy, Spain, Netherlands, Poland (prices in each site's currency)
- **Filters:** brand, size, condition (Vinted's 5 grades), category (3,000+ ids), gender, price range, date window, pagination
- **Free key** with just an email (no card): 1 full result a day, then the same JSON with the median and items locked, so you can build against it
- **Plans** from $12/month (5,000 requests) — [pricing](https://swanum.com/comps/pricing?ref=github)
- Docs: https://swanum.com/comps/docs · OpenAPI: https://swanum.com/comps/openapi.json · For AI agents: https://swanum.com/llms.txt

## Why this exists

Vinted has no official public API and no "sold items" search. Most Vinted scrapers treat a
listing that disappears as "sold", which also counts deleted, hidden and relisted items.
Comps records a sale only when it is confirmed; a listing that just disappears is never counted.

## Quickstart

1. [Get a free key](https://swanum.com/comps/signup?ref=github) with your email. The key is shown once on the dashboard.
2. Call it:

```bash
export COMPS_KEY="sc_live_..."
curl -G https://swanum.com/comps/api/v1/vinted/sold \
  -H "X-API-Key: $COMPS_KEY" \
  --data-urlencode "q=nike air force 1" -d country=FR
```

```json
{
  "query": {"q": "nike air force 1", "country": "FR"},
  "source": "vinted",
  "stats": {
    "count": 41, "currency": "EUR",
    "median": 38.0, "mean": 40.12, "p25": 30.0, "p75": 48.0,
    "min": 15.0, "max": 85.0, "outliers_removed": 2,
    "median_days_to_sell": 4.1,
    "sell_through": [{"within_days": 7, "sold_pct": 31, "...": "..."}]
  },
  "coverage": {"...": "how long this query has been tracked"},
  "pagination": {"total": 41, "next_offset": null},
  "items": ["...individual sales..."]
}
```

`coverage` tells you how long that query has been tracked, so you can tell "nothing sold"
apart from "not tracked yet". Every query you send is added to the tracking list.

## Examples

- Python: [`examples/sold_prices.py`](examples/sold_prices.py)
- JavaScript (Node 18+): [`examples/sold_prices.mjs`](examples/sold_prices.mjs)

```python
import os, requests

r = requests.get(
    "https://swanum.com/comps/api/v1/vinted/sold",
    headers={"X-API-Key": os.environ["COMPS_KEY"]},
    params={"q": "levis 501", "country": "DE", "condition": "used", "limit": 100},
    timeout=30,
)
r.raise_for_status()
s = r.json()["stats"]
print(s["median"], s["currency"], "from", s["count"], "sales")
```

### Where does it sell for more?

```bash
curl -G https://swanum.com/comps/api/v1/vinted/compare \
  -H "X-API-Key: $COMPS_KEY" \
  --data-urlencode "q=nike tech fleece"
```

## Endpoints

| Endpoint | What it returns |
|---|---|
| `GET /vinted/sold` | Sales for a query: `q`, `country`, `brand`, `size`, `condition`, `category`, `gender`, `min_price`, `max_price`, `days`, `limit` (≤240), `offset` |
| `GET /vinted/compare` | The same query across the 7 countries, medians in local currency and EUR |
| `GET /vinted/categories` | Category ids for the `category` filter (free, no quota) |
| `GET/POST /watches` | Watch a search: at most one email a day when new sales come in |
| `GET/POST /alerts` | One email once a search has enough sales |
| `GET /usage` | Your quota and how much is used this month |
| `GET /health` | Per-market status |

Base URL `https://swanum.com/comps/api/v1`. Full parameters: https://swanum.com/comps/docs

## Use it from ChatGPT, Claude or Cursor (MCP)

Server URL: `https://swanum.com/comps/mcp` (Streamable HTTP). With your key:

```json
{"mcpServers": {"comps": {"url": "https://swanum.com/comps/mcp?key=YOUR_KEY"}}}
```

## FAQ

**Does Vinted have an official API?** No public one, and no sold-items search.

**Is this a scraper I run myself?** No. It's a hosted API with one key: no proxies, no browser.
If you'd rather not write code, the [lookup page](https://swanum.com/comps?ref=github) shows the same numbers.

**Can I show the results in my own app?** Yes, on every plan: each user's own search, cached up to
24 hours. A shared database or redistribution needs a data licence (contact@swanum.com).
See the [terms](https://swanum.com/comps/terms).

## License

The example code in this repository is MIT licensed. The API is a hosted service by
[swanum](https://swanum.com/comps?ref=github).
