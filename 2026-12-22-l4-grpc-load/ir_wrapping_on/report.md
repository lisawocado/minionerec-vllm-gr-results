# MiniOneRec comparison: Office_Products, 4866 of 4866 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 0, reference 0. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0943 | 0.0978 | +0.35 | [+0.02, +0.66] |
| HR@3 | 0.1260 | 0.1286 | +0.27 | [-0.16, +0.70] |
| HR@5 | 0.1402 | 0.1430 | +0.29 | [-0.21, +0.76] |
| HR@10 | 0.1587 | 0.1683 | +0.97 | [+0.41, +1.52] |
| HR@20 | 0.1841 | 0.1950 | +1.09 | [+0.45, +1.75] |
| HR@50 | 0.2357 | 0.2454 | +0.97 | [+0.31, +1.62] |
| NDCG@1 | 0.0943 | 0.0978 | +0.35 | [+0.04, +0.68] |
| NDCG@3 | 0.1128 | 0.1162 | +0.33 | [+0.04, +0.63] |
| NDCG@5 | 0.1188 | 0.1221 | +0.34 | [+0.04, +0.64] |
| NDCG@10 | 0.1247 | 0.1301 | +0.54 | [+0.26, +0.84] |
| NDCG@20 | 0.1311 | 0.1368 | +0.57 | [+0.29, +0.85] |
| NDCG@50 | 0.1412 | 0.1467 | +0.54 | [+0.29, +0.80] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes
