# MiniOneRec comparison: Office_Products, 4866 of 4866 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 0, reference 0. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0943 | 0.0978 | +0.35 | [+0.02, +0.66] |
| HR@3 | 0.1260 | 0.1289 | +0.29 | [-0.14, +0.70] |
| HR@5 | 0.1402 | 0.1430 | +0.29 | [-0.21, +0.76] |
| HR@10 | 0.1587 | 0.1683 | +0.97 | [+0.41, +1.52] |
| HR@20 | 0.1841 | 0.1944 | +1.03 | [+0.37, +1.69] |
| HR@50 | 0.2357 | 0.2464 | +1.07 | [+0.41, +1.71] |
| NDCG@1 | 0.0943 | 0.0978 | +0.35 | [+0.04, +0.68] |
| NDCG@3 | 0.1128 | 0.1163 | +0.35 | [+0.06, +0.64] |
| NDCG@5 | 0.1188 | 0.1221 | +0.34 | [+0.04, +0.65] |
| NDCG@10 | 0.1247 | 0.1302 | +0.55 | [+0.26, +0.84] |
| NDCG@20 | 0.1311 | 0.1367 | +0.56 | [+0.28, +0.85] |
| NDCG@50 | 0.1412 | 0.1469 | +0.56 | [+0.31, +0.82] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes
