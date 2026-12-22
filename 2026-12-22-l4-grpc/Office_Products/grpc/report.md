# MiniOneRec comparison: Office_Products, 4866 of 4866 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 0, reference 0. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0943 | 0.0984 | +0.41 | [+0.08, +0.74] |
| HR@3 | 0.1260 | 0.1289 | +0.29 | [-0.12, +0.70] |
| HR@5 | 0.1402 | 0.1436 | +0.35 | [-0.14, +0.82] |
| HR@10 | 0.1587 | 0.1677 | +0.90 | [+0.33, +1.46] |
| HR@20 | 0.1841 | 0.1942 | +1.01 | [+0.37, +1.66] |
| HR@50 | 0.2357 | 0.2460 | +1.03 | [+0.37, +1.69] |
| NDCG@1 | 0.0943 | 0.0984 | +0.41 | [+0.08, +0.74] |
| NDCG@3 | 0.1128 | 0.1165 | +0.37 | [+0.08, +0.67] |
| NDCG@5 | 0.1188 | 0.1226 | +0.38 | [+0.09, +0.69] |
| NDCG@10 | 0.1247 | 0.1302 | +0.55 | [+0.27, +0.85] |
| NDCG@20 | 0.1311 | 0.1369 | +0.57 | [+0.29, +0.86] |
| NDCG@50 | 0.1412 | 0.1470 | +0.58 | [+0.32, +0.84] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes
