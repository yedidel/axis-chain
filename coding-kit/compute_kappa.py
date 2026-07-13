#!/usr/bin/env python3
"""Inter-rater reliability for the determinism classification study.

Usage:
    python compute_kappa.py                 # auto-find coding-sheet-*.csv (not blank)
    python compute_kappa.py a.csv b.csv c.csv

Reports, for both `determinism` (P/H/D) and `llm_hot` (Y/N/Y*):
  - Fleiss' kappa across all raters (headline)
  - pairwise Cohen's kappa and their mean
  - percent agreement (unanimous, and majority>=2)
  - agreement of the coder majority with the paper's current label
  - the full per-item disagreement list

Pure standard library. No fabricated numbers: it only reports what the CSVs contain.
"""
import csv, glob, sys, itertools
from collections import defaultdict

# Paper's current labels (from ANSWER-KEY.md). Used only for "agreement with paper".
PAPER = {
    "S01": ("P", "Y"),  "S02": ("D", "Y*"), "S03": ("H", "Y"),  "S04": ("P", "Y"),
    "S05": ("D", "Y"),  "S06": ("H", "Y"),  "S07": ("P", "Y"),  "S08": ("D", "Y*"),
    "S09": ("H", "Y"),  "S10": ("P", "N"),  "S11": ("D", "Y"),  "S12": ("H", "Y"),
    "S13": ("P", "Y"),  "S14": ("D", "Y"),  "S15": ("H", "Y"),  "S16": ("D", "N"),
    "S17": ("P", "Y"),  "S18": ("H", "Y"),
}
DET_CATS = ["P", "H", "D"]
HOT_CATS = ["Y", "N", "Y*"]


def norm_det(v):
    v = (v or "").strip().upper()
    m = {"P": "P", "PROB": "P", "PROBABILISTIC": "P",
         "H": "H", "HYB": "H", "HYBRID": "H",
         "D": "D", "DET": "D", "DETERMINISTIC": "D", "FORMAL": "D"}
    return m.get(v, v)


def norm_hot(v):
    v = (v or "").strip().upper().replace(" ", "")
    m = {"Y": "Y", "YES": "Y", "N": "N", "NO": "N",
         "Y*": "Y*", "YES*": "Y*", "Y-STAR": "Y*", "PLAN": "Y*"}
    return m.get(v, v)


def load(path):
    out = {}
    with open(path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            i = (row.get("id") or "").strip()
            if not i:
                continue
            out[i] = (norm_det(row.get("determinism")), norm_hot(row.get("llm_hot")))
    return out


def cohen(a, b, cats):
    """Cohen's kappa for two label lists (paired)."""
    n = len(a)
    if n == 0:
        return float("nan")
    po = sum(1 for x, y in zip(a, b) if x == y) / n
    ca = {c: a.count(c) / n for c in cats}
    cb = {c: b.count(c) / n for c in cats}
    pe = sum(ca[c] * cb[c] for c in cats)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def fleiss(rows, cats):
    """Fleiss' kappa. rows = list of per-item label lists (one entry per rater)."""
    N = len(rows)
    if N == 0:
        return float("nan")
    n = len(rows[0])
    P_items = []
    col_tot = defaultdict(int)
    for labels in rows:
        counts = {c: labels.count(c) for c in cats}
        for c in cats:
            col_tot[c] += counts[c]
        P_items.append((sum(v * v for v in counts.values()) - n) / (n * (n - 1)))
    Pbar = sum(P_items) / N
    p_j = {c: col_tot[c] / (N * n) for c in cats}
    Pe = sum(v * v for v in p_j.values())
    return 1.0 if Pe == 1 else (Pbar - Pe) / (1 - Pe)


def interpret(k):
    if k != k:  # nan
        return "n/a"
    for lo, txt in [(0.81, "almost perfect"), (0.61, "substantial"),
                    (0.41, "moderate"), (0.21, "fair"), (0.0, "slight")]:
        if k >= lo:
            return txt
    return "poor (<0)"


def majority(labels):
    counts = defaultdict(int)
    for x in labels:
        counts[x] += 1
    top = max(counts.values())
    winners = [c for c, v in counts.items() if v == top]
    return winners[0] if len(winners) == 1 else "TIE"


def analyze(name, idx, sheets, names, cats):
    ids = sorted(set().union(*[s.keys() for s in sheets]))
    rows, per_item = [], []
    for i in ids:
        labels = [s.get(i, ("", ""))[idx] for s in sheets]
        rows.append(labels)
        per_item.append((i, labels))
    print(f"\n{'='*70}\n{name}\n{'='*70}")
    fk = fleiss(rows, cats)
    print(f"Fleiss' kappa (all raters): {fk:.3f}  [{interpret(fk)}]")
    print("Pairwise Cohen's kappa:")
    cks = []
    for (ai, a), (bi, b) in itertools.combinations(list(enumerate(sheets)), 2):
        al = [s2[idx] for k in ids for s2 in [a.get(k, ("", ""))]]
        bl = [s2[idx] for k in ids for s2 in [b.get(k, ("", ""))]]
        ck = cohen(al, bl, cats)
        cks.append(ck)
        print(f"   {names[ai]:>12} vs {names[bi]:<12}: {ck:.3f}  [{interpret(ck)}]")
    if cks:
        print(f"   mean pairwise Cohen: {sum(cks)/len(cks):.3f}")
    unanimous = sum(1 for _, l in per_item if len(set(l)) == 1)
    maj2 = sum(1 for _, l in per_item if majority(l) != "TIE")
    n = len(per_item)
    print(f"Agreement: unanimous {unanimous}/{n} ({100*unanimous/n:.0f}%), "
          f"majority>=2 {maj2}/{n} ({100*maj2/n:.0f}%)")
    match = sum(1 for i, l in per_item
                if majority(l) == PAPER.get(i, ("", ""))[idx])
    print(f"Coder majority matches paper label: {match}/{n} ({100*match/n:.0f}%)")
    print("Disagreements (id: coder labels | paper):")
    any_d = False
    for i, l in per_item:
        if len(set(l)) > 1:
            any_d = True
            print(f"   {i}: {l}  | paper={PAPER.get(i,('',''))[idx]}")
    if not any_d:
        print("   none - all items unanimous")


def main():
    args = [a for a in sys.argv[1:]]
    if not args:
        args = [p for p in glob.glob("coding-sheet-*.csv") if "blank" not in p]
    if len(args) < 2:
        print("Need at least 2 coder CSVs. Found:", args)
        print("Name them coding-sheet-<name>.csv (copies of coding-sheet-blank.csv).")
        sys.exit(1)
    sheets = [load(p) for p in args]
    names = [p.replace("coding-sheet-", "").replace(".csv", "") for p in args]
    print(f"Loaded {len(sheets)} coders: {', '.join(names)}")
    analyze("DETERMINISM (P/H/D)", 0, sheets, names, DET_CATS)
    analyze("LLM-HOT (Y/N/Y*)", 1, sheets, names, HOT_CATS)
    print("\nReminder: report Fleiss' kappa for determinism as the headline. "
          "Adjudicate the disagreement list, then propagate any relabel to "
          "supplement-body.tex, tab:quant, and the H2/H3 text.")


if __name__ == "__main__":
    main()
