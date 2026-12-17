#!/usr/bin/env python3
"""Daily copper price for the design tools.

Fetches the latest LME copper cash settlement (USD per tonne, published free by westmetall.com)
and the ECB euro reference rate, and writes data/copper.json, which every designer reads to price
copper. Standard library only.

If either fetch fails, or the numbers look wrong, the file is left as it is (the last good value,
with its own date, stays on the site) and the script still exits 0, so a bad day never breaks the
site or sends failure emails. Run it by hand with:  python3 tools/update_copper.py
"""
import datetime
import json
import os
import re
import sys
import urllib.request

COPPER_URL = "https://www.westmetall.com/en/markdaten.php?action=table&field=LME_Cu_cash"
ECB_URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "copper.json")
MONTHS = {m: i + 1 for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July",
                                           "August", "September", "October", "November", "December"])}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; copper-price-job)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def parse_copper(html):
    """First data row of the table: (ISO date, cash settlement in USD per tonne)."""
    m = re.search(r"<td[^>]*>\s*(\d{1,2})\.\s*([A-Z][a-z]+)\s+(\d{4})\s*</td>\s*<td[^>]*>\s*([\d,]+\.?\d*)\s*</td>", html)
    if not m or m.group(2) not in MONTHS:
        raise ValueError("copper table not found")
    d = datetime.date(int(m.group(3)), MONTHS[m.group(2)], int(m.group(1)))
    return d.isoformat(), float(m.group(4).replace(",", ""))


def parse_ecb(xml):
    """(ISO date, US dollars per euro) from the ECB daily reference rates."""
    t = re.search(r"time=['\"](\d{4}-\d{2}-\d{2})['\"]", xml)
    r = re.search(r"currency=['\"]USD['\"]\s+rate=['\"]([\d.]+)['\"]", xml)
    if not t or not r:
        raise ValueError("ECB USD rate not found")
    return t.group(1), float(r.group(1))


def build(copper_html, ecb_xml, last):
    date, usd = parse_copper(copper_html)
    rate_date, usd_per_eur = parse_ecb(ecb_xml)
    if not 3000 <= usd <= 40000:
        raise ValueError(f"copper price out of range: {usd}")
    if not 0.7 <= usd_per_eur <= 1.6:
        raise ValueError(f"EUR/USD out of range: {usd_per_eur}")
    eur = round(usd / usd_per_eur)
    if last and last.get("eur_per_t") and abs(eur / last["eur_per_t"] - 1) > 0.25:
        raise ValueError(f"copper moved more than 25% in one update ({last['eur_per_t']} -> {eur}); check by hand")
    return {"eur_per_t": eur, "usd_per_t": usd, "usd_per_eur": usd_per_eur, "date": date, "rate_date": rate_date,
            "source": "LME copper cash settlement (westmetall.com); euro reference rate (European Central Bank)",
            "updated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")}


def main():
    try:
        with open(OUT, encoding="utf-8") as f:
            last = json.load(f)
    except (OSError, ValueError):
        last = None
    try:
        new = build(get(COPPER_URL), get(ECB_URL), last)
    except Exception as e:  # keep the last good value
        print(f"::warning::copper price not updated, keeping the last value: {e}")
        return 0
    if last and all(last.get(k) == new[k] for k in ("eur_per_t", "date", "rate_date")):
        print("copper price unchanged:", new["date"], new["eur_per_t"])
        return 0
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(new, f, indent=1)
        f.write("\n")
    print("copper price updated:", new["date"], new["eur_per_t"], "EUR/t")
    return 0


if __name__ == "__main__":
    sys.exit(main())
