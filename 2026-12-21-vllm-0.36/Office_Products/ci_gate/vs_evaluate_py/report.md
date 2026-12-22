# MiniOneRec comparison: Office_Products, 4866 of 4866 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 0, reference 0. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0943 | 0.0980 | +0.37 | [+0.04, +0.70] |
| HR@3 | 0.1260 | 0.1289 | +0.29 | [-0.14, +0.72] |
| HR@5 | 0.1402 | 0.1426 | +0.25 | [-0.25, +0.72] |
| HR@10 | 0.1587 | 0.1673 | +0.86 | [+0.31, +1.42] |
| HR@20 | 0.1841 | 0.1944 | +1.03 | [+0.39, +1.69] |
| HR@50 | 0.2357 | 0.2462 | +1.05 | [+0.41, +1.69] |
| NDCG@1 | 0.0943 | 0.0980 | +0.37 | [+0.06, +0.70] |
| NDCG@3 | 0.1128 | 0.1164 | +0.36 | [+0.06, +0.65] |
| NDCG@5 | 0.1188 | 0.1221 | +0.33 | [+0.04, +0.64] |
| NDCG@10 | 0.1247 | 0.1300 | +0.53 | [+0.24, +0.82] |
| NDCG@20 | 0.1311 | 0.1368 | +0.56 | [+0.29, +0.85] |
| NDCG@50 | 0.1412 | 0.1469 | +0.57 | [+0.31, +0.82] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes
