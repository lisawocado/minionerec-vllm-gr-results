# Office_Products: unconstrained Beam baseline

## gr_none vs evaluate.py

# MiniOneRec comparison: Office_Products, 4866 of 4866 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 200579, reference 0. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0943 | 0.0397 | -5.47 | [-6.17, -4.81] |
| HR@3 | 0.1260 | 0.0744 | -5.16 | [-5.84, -4.52] |
| HR@5 | 0.1402 | 0.0882 | -5.20 | [-5.88, -4.52] |
| HR@10 | 0.1587 | 0.1017 | -5.69 | [-6.39, -5.01] |
| HR@20 | 0.1841 | 0.1128 | -7.13 | [-7.93, -6.37] |
| HR@50 | 0.2357 | 0.1315 | -10.42 | [-11.28, -9.58] |
| NDCG@1 | 0.0943 | 0.0397 | -5.47 | [-6.17, -4.79] |
| NDCG@3 | 0.1128 | 0.0601 | -5.28 | [-5.87, -4.70] |
| NDCG@5 | 0.1188 | 0.0657 | -5.30 | [-5.86, -4.75] |
| NDCG@10 | 0.1247 | 0.0702 | -5.45 | [-5.99, -4.92] |
| NDCG@20 | 0.1311 | 0.0731 | -5.81 | [-6.33, -5.28] |
| NDCG@50 | 0.1412 | 0.0768 | -6.44 | [-6.94, -5.93] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): not shown

Invalid SIDs: 200579 of 243300 beams (82.44%), 77.29% of top-10 beams; rows with one in the top 10: 4617; top-1 invalid: 3333.

## native vs evaluate.py

# MiniOneRec comparison: Office_Products, 4866 of 4866 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 200497, reference 0. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0943 | 0.0413 | -5.30 | [-6.00, -4.62] |
| HR@3 | 0.1260 | 0.0736 | -5.24 | [-5.90, -4.60] |
| HR@5 | 0.1402 | 0.0882 | -5.20 | [-5.90, -4.54] |
| HR@10 | 0.1587 | 0.1025 | -5.61 | [-6.31, -4.93] |
| HR@20 | 0.1841 | 0.1124 | -7.17 | [-7.97, -6.41] |
| HR@50 | 0.2357 | 0.1313 | -10.44 | [-11.30, -9.60] |
| NDCG@1 | 0.0943 | 0.0413 | -5.30 | [-6.00, -4.62] |
| NDCG@3 | 0.1128 | 0.0603 | -5.26 | [-5.85, -4.67] |
| NDCG@5 | 0.1188 | 0.0664 | -5.24 | [-5.80, -4.69] |
| NDCG@10 | 0.1247 | 0.0710 | -5.37 | [-5.91, -4.83] |
| NDCG@20 | 0.1311 | 0.0736 | -5.75 | [-6.28, -5.23] |
| NDCG@50 | 0.1412 | 0.0774 | -6.39 | [-6.89, -5.88] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): not shown

Invalid SIDs: 200497 of 243300 beams (82.41%), 77.30% of top-10 beams; rows with one in the top 10: 4620; top-1 invalid: 3313.

## gr_table vs evaluate.py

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

Invalid SIDs: 0 of 243300 beams (0.00%), 0.00% of top-10 beams; rows with one in the top 10: 0; top-1 invalid: 0.

## gr_none (candidate) vs native (reference)

# MiniOneRec comparison: Office_Products, 4866 of 4866 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 200579, reference 200497. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0413 | 0.0397 | -0.16 | [-0.29, -0.06] |
| HR@3 | 0.0736 | 0.0744 | +0.08 | [+0.02, +0.16] |
| HR@5 | 0.0882 | 0.0882 | +0.00 | [-0.08, +0.08] |
| HR@10 | 0.1025 | 0.1017 | -0.08 | [-0.18, +0.02] |
| HR@20 | 0.1124 | 0.1128 | +0.04 | [-0.04, +0.12] |
| HR@50 | 0.1313 | 0.1315 | +0.02 | [-0.08, +0.12] |
| NDCG@1 | 0.0413 | 0.0397 | -0.16 | [-0.29, -0.06] |
| NDCG@3 | 0.0603 | 0.0601 | -0.02 | [-0.08, +0.04] |
| NDCG@5 | 0.0664 | 0.0657 | -0.06 | [-0.12, -0.01] |
| NDCG@10 | 0.0710 | 0.0702 | -0.08 | [-0.14, -0.03] |
| NDCG@20 | 0.0736 | 0.0731 | -0.05 | [-0.10, -0.01] |
| NDCG@50 | 0.0774 | 0.0768 | -0.06 | [-0.11, -0.01] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes

Agreement gr_none vs native on 4866 rows: top-10 sets equal 3649, top-10 lists equal 1267, top-1 equal 4751, mean top-10 overlap 0.974, top-50 sets equal 959; shared beams 236869, mean abs score gap 0.045421800831120275.

## gr_table (candidate) vs gr_none (reference)

# MiniOneRec comparison: Office_Products, 4866 of 4866 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 0, reference 200579. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0397 | 0.0978 | +5.82 | [+5.16, +6.49] |
| HR@3 | 0.0744 | 0.1286 | +5.43 | [+4.79, +6.08] |
| HR@5 | 0.0882 | 0.1430 | +5.49 | [+4.85, +6.14] |
| HR@10 | 0.1017 | 0.1683 | +6.66 | [+5.96, +7.36] |
| HR@20 | 0.1128 | 0.1950 | +8.22 | [+7.46, +9.02] |
| HR@50 | 0.1315 | 0.2454 | +11.39 | [+10.48, +12.29] |
| NDCG@1 | 0.0397 | 0.0978 | +5.82 | [+5.18, +6.49] |
| NDCG@3 | 0.0601 | 0.1162 | +5.61 | [+5.04, +6.18] |
| NDCG@5 | 0.0657 | 0.1221 | +5.64 | [+5.11, +6.19] |
| NDCG@10 | 0.0702 | 0.1301 | +5.99 | [+5.48, +6.52] |
| NDCG@20 | 0.0731 | 0.1368 | +6.37 | [+5.87, +6.88] |
| NDCG@50 | 0.0768 | 0.1467 | +6.99 | [+6.49, +7.48] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes

Agreement gr_table vs gr_none on 4866 rows: top-10 sets equal 7, top-10 lists equal 0, top-1 equal 1257, mean top-10 overlap 0.194, top-50 sets equal 0; shared beams 38660, mean abs score gap 1.2348454148178574.

## gr_table (candidate) vs native (reference)

# MiniOneRec comparison: Office_Products, 4866 of 4866 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 0, reference 200497. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0413 | 0.0978 | +5.65 | [+4.99, +6.33] |
| HR@3 | 0.0736 | 0.1286 | +5.51 | [+4.87, +6.14] |
| HR@5 | 0.0882 | 0.1430 | +5.49 | [+4.85, +6.14] |
| HR@10 | 0.1025 | 0.1683 | +6.58 | [+5.88, +7.27] |
| HR@20 | 0.1124 | 0.1950 | +8.26 | [+7.50, +9.06] |
| HR@50 | 0.1313 | 0.2454 | +11.41 | [+10.50, +12.31] |
| NDCG@1 | 0.0413 | 0.0978 | +5.65 | [+5.01, +6.31] |
| NDCG@3 | 0.0603 | 0.1162 | +5.59 | [+5.02, +6.16] |
| NDCG@5 | 0.0664 | 0.1221 | +5.58 | [+5.05, +6.13] |
| NDCG@10 | 0.0710 | 0.1301 | +5.91 | [+5.39, +6.44] |
| NDCG@20 | 0.0736 | 0.1368 | +6.32 | [+5.82, +6.83] |
| NDCG@50 | 0.0774 | 0.1467 | +6.93 | [+6.43, +7.42] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes

Agreement gr_table vs native on 4866 rows: top-10 sets equal 8, top-10 lists equal 0, top-1 equal 1271, mean top-10 overlap 0.193, top-50 sets equal 0; shared beams 38708, mean abs score gap 1.2339007615079516.

