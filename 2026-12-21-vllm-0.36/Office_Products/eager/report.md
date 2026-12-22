# MiniOneRec comparison: Office_Products, 4866 of 4866 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 0, reference 0. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0943 | 0.0982 | +0.39 | [+0.06, +0.72] |
| HR@3 | 0.1260 | 0.1293 | +0.33 | [-0.10, +0.74] |
| HR@5 | 0.1402 | 0.1430 | +0.29 | [-0.21, +0.76] |
| HR@10 | 0.1587 | 0.1675 | +0.88 | [+0.31, +1.44] |
| HR@20 | 0.1841 | 0.1944 | +1.03 | [+0.37, +1.69] |
| HR@50 | 0.2357 | 0.2460 | +1.03 | [+0.37, +1.69] |
| NDCG@1 | 0.0943 | 0.0982 | +0.39 | [+0.06, +0.74] |
| NDCG@3 | 0.1128 | 0.1167 | +0.38 | [+0.09, +0.68] |
| NDCG@5 | 0.1188 | 0.1224 | +0.36 | [+0.06, +0.67] |
| NDCG@10 | 0.1247 | 0.1301 | +0.54 | [+0.25, +0.84] |
| NDCG@20 | 0.1311 | 0.1369 | +0.58 | [+0.30, +0.87] |
| NDCG@50 | 0.1412 | 0.1470 | +0.58 | [+0.32, +0.83] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes
