# MiniOneRec comparison: Industrial_and_Scientific, 4533 of 4533 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 0, reference 0. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0858 | 0.0834 | -0.24 | [-0.53, +0.04] |
| HR@3 | 0.1132 | 0.1112 | -0.20 | [-0.60, +0.20] |
| HR@5 | 0.1328 | 0.1299 | -0.29 | [-0.73, +0.18] |
| HR@10 | 0.1582 | 0.1593 | +0.11 | [-0.38, +0.60] |
| HR@20 | 0.1926 | 0.1882 | -0.44 | [-1.01, +0.11] |
| HR@50 | 0.2442 | 0.2429 | -0.13 | [-0.75, +0.49] |
| NDCG@1 | 0.0858 | 0.0834 | -0.24 | [-0.53, +0.07] |
| NDCG@3 | 0.1014 | 0.0993 | -0.21 | [-0.49, +0.06] |
| NDCG@5 | 0.1095 | 0.1071 | -0.24 | [-0.50, +0.02] |
| NDCG@10 | 0.1176 | 0.1166 | -0.10 | [-0.34, +0.15] |
| NDCG@20 | 0.1262 | 0.1239 | -0.23 | [-0.48, +0.01] |
| NDCG@50 | 0.1364 | 0.1348 | -0.17 | [-0.39, +0.06] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes
