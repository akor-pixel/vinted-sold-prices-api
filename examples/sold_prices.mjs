// Median sold price on Vinted for a search.
// Usage: COMPS_KEY=... node sold_prices.mjs "levis 501" DE
const [q = "levis 501", country = "FR"] = process.argv.slice(2);

const url = new URL("https://swanum.com/comps/api/v1/vinted/sold");
url.search = new URLSearchParams({ q, country });

const res = await fetch(url, { headers: { "X-API-Key": process.env.COMPS_KEY } });
if (!res.ok) throw new Error((await res.json()).error.message);
const { stats, items } = await res.json();
console.log(`${q} on Vinted ${country}: median ${stats.median} ${stats.currency} from ${stats.count} sales`);
console.log(items.slice(0, 10));
