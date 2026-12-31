import csv
from statistics import mean
omit = 13
with open("results/donors.csv", encoding="utf-8") as f:
 rows = list(csv.DictReader(f))
kept = [r for r in rows if int(r["line"]) != omit]
assert len(kept) == 3
print("Omitted:", omit)
print("Lines kept:", [r["line"] for r in kept])
print("Difference:", round(mean(float(r["delta"]) for r in kept), 6))
