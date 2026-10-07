# Vinted sold prices API (and eBay US)

**What did it actually sell for?** [Comps](https://swanum.com/comps) is a REST API that returns
*sold* prices — not asking prices — from Vinted and eBay US, as JSON: median, quartiles,
time to sell, sell-through and the individual sold items.

- **Vinted:** France, Germany, UK, Italy, Spain, Netherlands, Poland (prices in each site's currency)
- **eBay:** US
- **Free beta:** 10,000 requests a month, sign up with just an email — no card, no password
- Docs: https://swanum.com/comps/docs · OpenAPI: https://swanum.com/comps/openapi.json

## Why this exists

Vinted has no official public API, and its website has no "sold items" search. The only way to
know what something sells for is to watch listings over time. Comps does that: it tracks
listings and records a sale **only when the item page itself says "Sold"**. A listing that just
disappears (deleted, hidden) is never counted as a sale.

eBay hides its sold search behind a sign-in, so for eBay US we follow listings in eBay's public
search and read each public item page after it ends.

## Quickstart

1. [Sign up](https://swanum.com/comps/signup) with your email. Your key is shown once on the dashboard.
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
    "median_days_to_sell": 4.1
  },
  "coverage": {"...": "how long this query has been tracked"},
  "items": ["...individual sold items..."]
}
```

`coverage` tells you how long we have been tracking that query, so you can tell
"nothing sold" apart from "not tracked yet". Every query you send is added to the tracking
list, so coverage grows where people actually search.

## Examples

- Python: [`examples/sold_prices.py`](examples/sold_prices.py)
- JavaScript (Node 18+): [`examples/sold_prices.mjs`](examples/sold_prices.mjs)

### Python

```python
import os, requests

r = requests.get(
    "https://swanum.com/comps/api/v1/vinted/sold",
    headers={"X-API-Key": os.environ["COMPS_KEY"]},
    params={"q": "levis 501", "country": "DE", "condition": "used"},
    timeout=30,
)
r.raise_for_status()
s = r.json()["stats"]
print(s["median"], s["currency"], "from", s["count"], "sales")
```

### eBay US sold prices

```bash
curl -G https://swanum.com/comps/api/v1/ebay/sold \
  -H "X-API-Key: $COMPS_KEY" \
  --data-urlencode "q=nintendo switch oled" -d exclude=box,case,lot
```

## Endpoints

| Endpoint | What it returns |
|---|---|
| `GET /vinted/sold` | Sold Vinted items for a query: `q`, `country`, `brand`, `size`, `condition`, `days`, `limit` |
| `GET /ebay/sold` | Sold eBay US items: `q`, `condition`, `min_price`, `max_price`, `category_id`, `exclude`, `sort` |
| `GET /usage` | Your quota and how much is used this month |
| `GET /health` | Per-market status |

Full parameter list: https://swanum.com/comps/docs

## FAQ

**Does Vinted have an official API?** No public one. Comps builds sold history by tracking
listings and confirming each sale on the item page.

**Is this a scraper I run myself?** No — it's a hosted API with one key. If you'd rather not
write code, the [lookup page](https://swanum.com/comps) shows the same numbers in the browser.

**Is it free?** Yes, during the beta (10,000 requests a month).

## License

The example code in this repository is MIT licensed. The API is a hosted service by
[swanum](https://swanum.com/comps).
