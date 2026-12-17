# MiniOneRec comparison: Office_Products, 4866 of 4866 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 0, reference 0. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0943 | 0.0980 | +0.37 | [+0.04, +0.70] |
| HR@3 | 0.1260 | 0.1284 | +0.25 | [-0.18, +0.66] |
| HR@5 | 0.1402 | 0.1426 | +0.25 | [-0.25, +0.72] |
| HR@10 | 0.1587 | 0.1679 | +0.92 | [+0.37, +1.48] |
| HR@20 | 0.1841 | 0.1946 | +1.05 | [+0.41, +1.71] |
| HR@50 | 0.2357 | 0.2458 | +1.01 | [+0.35, +1.66] |
| NDCG@1 | 0.0943 | 0.0980 | +0.37 | [+0.06, +0.70] |
| NDCG@3 | 0.1128 | 0.1162 | +0.33 | [+0.04, +0.63] |
| NDCG@5 | 0.1188 | 0.1220 | +0.33 | [+0.03, +0.63] |
| NDCG@10 | 0.1247 | 0.1301 | +0.54 | [+0.25, +0.83] |
| NDCG@20 | 0.1311 | 0.1367 | +0.56 | [+0.28, +0.85] |
| NDCG@50 | 0.1412 | 0.1468 | +0.55 | [+0.29, +0.81] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes
