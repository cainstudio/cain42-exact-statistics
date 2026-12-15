"""Exact paired tests on whole-number counts. Standard library only."""
from collections import Counter
from fractions import Fraction
def signflip(diffs, sides=2):
    """Exact sign-flip test. diffs: integer paired differences, for example solved tasks in arm A minus arm B, per seed.
    Counts all 2^n sign patterns without listing them. Integers make ties exact."""
    if any(not isinstance(d, int) for d in diffs): raise TypeError('use whole-number counts, not rounded rates')
    c = Counter({0: 1})
    for d in diffs:
        n = Counter()
        for s, k in c.items(): n[s + d] += k; n[s - d] += k
        c = n
    t = sum(diffs); hit = sum(k for s, k in c.items() if (abs(s) >= abs(t) if sides == 2 else s >= t)); return Fraction(hit, 2 ** len(diffs))
def holm(ps):
    """Holm-corrected p-values, in the original order."""
    r, m = [0] * len(ps), 0
    for k, i in enumerate(sorted(range(len(ps)), key=lambda i: ps[i])): m = max(m, min(1, (len(ps) - k) * ps[i])); r[i] = m
    return r
