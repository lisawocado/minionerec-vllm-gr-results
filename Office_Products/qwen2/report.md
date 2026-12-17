# MiniOneRec comparison: Office_Products, 4866 of 4866 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 0, reference 0. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0943 | 0.0982 | +0.39 | [+0.06, +0.72] |
| HR@3 | 0.1260 | 0.1289 | +0.29 | [-0.14, +0.70] |
| HR@5 | 0.1402 | 0.1428 | +0.27 | [-0.23, +0.74] |
| HR@10 | 0.1587 | 0.1685 | +0.99 | [+0.43, +1.54] |
| HR@20 | 0.1841 | 0.1948 | +1.07 | [+0.43, +1.73] |
| HR@50 | 0.2357 | 0.2466 | +1.09 | [+0.43, +1.73] |
| NDCG@1 | 0.0943 | 0.0982 | +0.39 | [+0.06, +0.72] |
| NDCG@3 | 0.1128 | 0.1164 | +0.36 | [+0.07, +0.66] |
| NDCG@5 | 0.1188 | 0.1222 | +0.34 | [+0.05, +0.65] |
| NDCG@10 | 0.1247 | 0.1304 | +0.57 | [+0.28, +0.87] |
| NDCG@20 | 0.1311 | 0.1369 | +0.58 | [+0.30, +0.87] |
| NDCG@50 | 0.1412 | 0.1471 | +0.58 | [+0.32, +0.84] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes
