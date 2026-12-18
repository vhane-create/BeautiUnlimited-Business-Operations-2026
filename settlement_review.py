"""BeautiUnlimited Salon & Spa LLC | Synthetic settlement review, USD cents."""
from collections import Counter

# Batch, site, gross card sales, refunds, fees, reported deposit
SAMPLE = [
    ("S01", "MO", 125000, 5000, 3360, 116640),
    ("S02", "IL", 98000, 0, 2744, 95256),
    ("S03", "MO", 82500, 2500, 2240, 80260),
    ("S04", "IL", 64000, 1500, 1750, 59000),
]

def review(rows):
    seen = set()
    results = []
    for batch, site, sales, refunds, fees, deposit in rows:
        if not batch or site not in {"MO", "IL"} or (site, batch) in seen:
            raise ValueError("Missing or duplicate key, or unknown site")
        if any(type(n) is not int or n < 0 for n in (sales, refunds, fees, deposit)):
            raise ValueError("Expected nonnegative integer cents")
        seen.add((site, batch))
        expected = sales - refunds - fees
        results.append((site, batch, expected, deposit - expected))
    return results

if __name__ == "__main__":
    totals = Counter()
    print("Site  Batch  Expected USD  Difference USD  Decision")
    for site, batch, expected, delta in review(SAMPLE):
        totals[site] += delta
        print(f"{site:5} {batch:6} {expected/100:12.2f} {delta/100:+15.2f}  "
              f"{'Review' if delta else 'Matched'}")
    print(f"Combined difference USD {sum(totals.values())/100:+.2f}")
