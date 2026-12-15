"""Compares the fast test with a full listing of every sign pattern."""
import itertools, random
from exactstats import signflip, holm
r = random.Random(1); bad = 0
for _ in range(2000):
    d = [r.randint(-6, 6) for _ in range(r.randint(1, 9))]; t = sum(d); g = [sum(s * v for s, v in zip(q, d)) for q in itertools.product((-1, 1), repeat=len(d))]
    bad += signflip(d) * len(g) != sum(abs(x) >= abs(t) for x in g); bad += signflip(d, 1) * len(g) != sum(x >= t for x in g)
assert bad == 0; assert signflip([0, 0, 0]) == 1; assert [round(x, 3) for x in holm([.01, .04, .03])] == [.03, .06, .06]
try: signflip([.1]); raise SystemExit('rates were accepted')
except TypeError: pass
few = sum(signflip([r.choice((-1, 1)) * r.randint(0, 5) for _ in range(12)]) <= .05 for _ in range(4000)) / 4000; assert few <= .06, few
print(f'PASS: 4,000 comparisons with a full listing agree; false alarms under no effect: {100*few:.1f}%')
