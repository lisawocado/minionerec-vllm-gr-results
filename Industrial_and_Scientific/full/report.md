# MiniOneRec comparison: Industrial_and_Scientific, 4533 of 4533 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 0, reference 0. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0858 | 0.0838 | -0.20 | [-0.49, +0.09] |
| HR@3 | 0.1132 | 0.1112 | -0.20 | [-0.60, +0.20] |
| HR@5 | 0.1328 | 0.1297 | -0.31 | [-0.75, +0.15] |
| HR@10 | 0.1582 | 0.1591 | +0.09 | [-0.40, +0.57] |
| HR@20 | 0.1926 | 0.1866 | -0.60 | [-1.17, -0.04] |
| HR@50 | 0.2442 | 0.2424 | -0.18 | [-0.79, +0.42] |
| NDCG@1 | 0.0858 | 0.0838 | -0.20 | [-0.49, +0.11] |
| NDCG@3 | 0.1014 | 0.0995 | -0.20 | [-0.47, +0.08] |
| NDCG@5 | 0.1095 | 0.1072 | -0.23 | [-0.50, +0.03] |
| NDCG@10 | 0.1176 | 0.1167 | -0.09 | [-0.34, +0.16] |
| NDCG@20 | 0.1262 | 0.1237 | -0.25 | [-0.50, -0.01] |
| NDCG@50 | 0.1364 | 0.1348 | -0.16 | [-0.39, +0.07] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes
