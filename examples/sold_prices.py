"""Median sold price on Vinted for a search. Usage: COMPS_KEY=... python sold_prices.py "levis 501" DE"""
import os
import sys

import requests

q = sys.argv[1] if len(sys.argv) > 1 else "levis 501"
country = sys.argv[2] if len(sys.argv) > 2 else "FR"

r = requests.get(
    "https://swanum.com/comps/api/v1/vinted/sold",
    headers={"X-API-Key": os.environ["COMPS_KEY"]},
    params={"q": q, "country": country},
    timeout=30,
)
r.raise_for_status()
data = r.json()
s = data["stats"]
print(f"{q} on Vinted {country}: median {s['median']} {s['currency']} from {s['count']} sales")
for item in data["items"][:10]:
    print(" ", item)
