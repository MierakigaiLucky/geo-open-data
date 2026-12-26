"""Repeats the main tables of the study from coded_comments.csv and coder_check.csv. Python 3, no packages. Usage: python3 scripts/analyze.py"""
import csv, random
from collections import Counter, defaultdict
from pathlib import Path

D = Path(__file__).resolve().parent.parent
read = lambda f: list(csv.DictReader(open(D / f, encoding="utf-8-sig")))
rows = read("coded_comments.csv")
random.seed(7)


def share(r):
    c = Counter(x["stance"] for x in r)
    return c["-1"] / max(1, c["-1"] + c["1"])


def margin(r, times=600):
    """95% interval: draws whole posts first, then comments inside each post."""
    g = defaultdict(list)
    for x in r:
        if x["stance"] != "0": g[x["post_id"]].append(x)
    posts = list(g)
    out = sorted(share([c for p in random.choices(posts, k=len(posts)) for c in random.choices(g[p], k=len(g[p]))]) for _ in range(times))
    return out[int(.025 * times)], out[int(.975 * times)]


def kappa(a, b):
    n = len(a); po = sum(x == y for x, y in zip(a, b)) / n; A, B = Counter(a), Counter(b)
    pe = sum(A[k] * B[k] for k in A) / n / n
    return po, (po - pe) / (1 - pe)


def show(name, r):
    if any(x["stance"] != "0" for x in r):
        lo, hi = margin(r); n = sum(x["stance"] != "0" for x in r); print(f"  {name:26} {n:5} with a position  {100 * share(r):.0f}%  ({100 * lo:.0f} to {100 * hi:.0f})  posts {len({x['post_id'] for x in r if x['stance'] != '0'})}")


def reasons(name, r):
    r = [x["reasons"].split("|") for x in r if x["stance"] == "-1" and x["reasons"]]; c = Counter(k for x in r for k in x)
    print(f"  {name:26}", {k: round(100 * c[k] / len(r)) for k in ("IDENTITY", "PRIORITY", "TASTE", "EGO", "FUNCTION", "HERITAGE", "RELIGION")})


gates = [x for x in rows if x["group"] == "gates"]; city = [x for x in gates if x["post_place"] == "bandung"]; out = [x for x in gates if x["post_place"] == "outside"]
print("Share that rejects, of items with a position (95% interval)")
show("Bandung, all", city); show("Outside Bandung, all", out); show("Threads, all", [x for x in rows if x["group"] == "threads"])
for p in ("2025-11", "2026-04", "2026-10", "2026-12"): show("Bandung " + p, [x for x in city if x["post_period"] == p])
for t in ("friendly", "news", "critical"):
    show(t + ", Bandung", [x for x in city if x["post_tone"] == t]); show(t + ", outside", [x for x in out if x["post_tone"] == t])
print("Reasons, % of rejecting comments that give a reason")
for p in ("2025-11", "2026-04", "2026-10", "2026-12"): reasons("Bandung " + p, [x for x in city if x["post_period"] == p])
reasons("Outside Bandung", out); reasons("Threads", [x for x in rows if x["group"] == "threads"])
print("Ridwan Kamil, where he is mentioned")
for g in ("gates", "ridwan_kamil", "threads"):
    r = [x["ridwan_kamil"] for x in rows if x["group"] == g]; c = Counter(x for x in r if x)
    print(f"  {g:14} mentioned {sum(c.values())} of {len(r)}, negative {c['-1']}, positive {c['1']}, neutral {c['0']}")
k = read("coder_check.csv")
print("Two coders,", len(k), "items (agreement, kappa)")
print("  rejects or not  %.2f  %.2f" % kappa([x["stance_gpt"] == "-1" for x in k], [x["stance_claude"] == "-1" for x in k]))
print("  position        %.2f  %.2f" % kappa([x["stance_gpt"] for x in k], [x["stance_claude"] for x in k]))
print("  Ridwan Kamil    %.2f  %.2f" % kappa([x["ridwan_kamil_gpt"] for x in k], [x["ridwan_kamil_claude"] for x in k]))
