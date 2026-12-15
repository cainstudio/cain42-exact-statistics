"""Shows how rounding solve rates before an exact test makes p-values too small, on real V7 data."""
import json, itertools
from exactstats import signflip, holm
D = json.load(open('v7_bitvector_counts.json')); n = D['tasks_per_seed']
def rounded(x, y):
    """The method V7 used: rates rounded to 6 decimals, then compared with a tolerance of 1e-12."""
    d = [round(a / n, 6) - round(b / n, 6) for a, b in zip(x, y)]; o = sum(d) / len(d); return sum(sum(s * v for s, v in zip(g, d)) / len(d) >= o - 1e-12 for g in itertools.product((-1., 1.), repeat=len(d))) / 2 ** len(d)
T = D['tests']; ex = [signflip([a - b for a, b in zip(t['solved_a'], t['solved_b'])], 1) for t in T.values()]; ro = [rounded(t['solved_a'], t['solved_b']) for t in T.values()]
print('test  rounded   exact     rounded+Holm  exact+Holm')
for h, r, e, rh, eh in zip(T, ro, ex, holm(ro), holm(ex)): print(f'{h}    {r:.6f}  {float(e):.6f}  {rh:.4f}        {float(eh):.4f}   {"<- crosses 0.05" if rh < .05 <= eh else ""}')
