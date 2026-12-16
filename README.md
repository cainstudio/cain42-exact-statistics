# Exact paired statistics, and the rounding bug that inflated a CAIN-42 result

Two small functions: an exact sign-flip test on whole-number counts, and Holm correction. They exist because our own [Superorganism V7](https://github.com/cainstudio/cain42-superorganism-v7-recursive-evolution) got this wrong.

## The bug
V7 ran its exact test on solve rates rounded to six decimals, and compared sums with a tolerance of 1e-12. Rounding errors are far larger than that, so sign patterns that tie exactly with the observed result were missed. The p-values came out too small.

Output of `demo.py` on V7's bit-vector counts:
```
test  rounded   exact     rounded+Holm  exact+Holm
H1    0.000244  0.000244  0.0015        0.0015   
H2    0.039062  0.039062  0.0781        0.0781   
H3    0.011719  0.015625  0.0488        0.0781   <- crosses 0.05
H4    0.043945  0.048828  0.0781        0.0781   
H5    0.012695  0.016602  0.0488        0.0781   <- crosses 0.05
H6    0.009766  0.015625  0.0488        0.0781   <- crosses 0.05
```
For H3, H5 and H6 the result changed from significant to not significant. The published count for this domain was 5 of 6; with exact values and the frozen rule it is 1 of 6. The rest of that change comes from two tests that were passed without being significant. Full story: [V6 and V7 audit](https://github.com/cainstudio/cain42-superorganism-v6-v7-audit-2026-12-15).

## Use
```python
from exactstats import signflip, holm
signflip([3, 1, 0, 2, -1, 4])        # solved tasks in A minus B, one number per seed
holm([0.01, 0.04, 0.03])
```
`python3 test_exactstats.py` checks the function against a full listing of all sign patterns. `python3 demo.py` reproduces the table. Standard library only.

## Rule of thumb
Test counts, not rates. If you must use floating-point numbers, the tolerance has to be larger than the rounding error.

## Limits
The sign-flip test assumes that, with no effect, each paired difference is as likely to be positive as negative. It treats seeds as independent.

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · External verification of this repository: open

## External verification of CAIN-42
[Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) signed a paid offline review of 100 public repositories (165 checks, 8 December 2026). [Darla Brown](https://zenodo.org/records/25246277) signed a reproduction of the frozen KSR-81R engine (15 December 2026; raw output not public yet). Neither covered this repository.
