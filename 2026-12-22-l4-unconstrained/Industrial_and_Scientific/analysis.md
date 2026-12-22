# Industrial_and_Scientific: unconstrained Beam baseline

## gr_none vs evaluate.py

# MiniOneRec comparison: Industrial_and_Scientific, 4533 of 4533 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 178315, reference 0. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0858 | 0.0435 | -4.24 | [-4.83, -3.66] |
| HR@3 | 0.1132 | 0.0690 | -4.41 | [-5.03, -3.79] |
| HR@5 | 0.1328 | 0.0874 | -4.54 | [-5.16, -3.93] |
| HR@10 | 0.1582 | 0.1061 | -5.21 | [-5.89, -4.54] |
| HR@20 | 0.1926 | 0.1246 | -6.79 | [-7.54, -6.07] |
| HR@50 | 0.2442 | 0.1507 | -9.35 | [-10.21, -8.49] |
| NDCG@1 | 0.0858 | 0.0435 | -4.24 | [-4.83, -3.64] |
| NDCG@3 | 0.1014 | 0.0582 | -4.33 | [-4.88, -3.78] |
| NDCG@5 | 0.1095 | 0.0658 | -4.37 | [-4.88, -3.88] |
| NDCG@10 | 0.1176 | 0.0718 | -4.58 | [-5.06, -4.10] |
| NDCG@20 | 0.1262 | 0.0764 | -4.98 | [-5.45, -4.52] |
| NDCG@50 | 0.1364 | 0.0815 | -5.49 | [-5.95, -5.05] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): not shown

Invalid SIDs: 178315 of 226650 beams (78.67%), 73.97% of top-10 beams; rows with one in the top 10: 4228; top-1 invalid: 2925.

## native vs evaluate.py

# MiniOneRec comparison: Industrial_and_Scientific, 4533 of 4533 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 178575, reference 0. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0858 | 0.0432 | -4.26 | [-4.85, -3.68] |
| HR@3 | 0.1132 | 0.0684 | -4.48 | [-5.10, -3.86] |
| HR@5 | 0.1328 | 0.0871 | -4.57 | [-5.21, -3.95] |
| HR@10 | 0.1582 | 0.1057 | -5.25 | [-5.93, -4.59] |
| HR@20 | 0.1926 | 0.1244 | -6.82 | [-7.57, -6.09] |
| HR@50 | 0.2442 | 0.1498 | -9.44 | [-10.30, -8.60] |
| NDCG@1 | 0.0858 | 0.0432 | -4.26 | [-4.85, -3.66] |
| NDCG@3 | 0.1014 | 0.0577 | -4.37 | [-4.93, -3.82] |
| NDCG@5 | 0.1095 | 0.0656 | -4.39 | [-4.91, -3.90] |
| NDCG@10 | 0.1176 | 0.0715 | -4.61 | [-5.09, -4.13] |
| NDCG@20 | 0.1262 | 0.0762 | -5.01 | [-5.47, -4.54] |
| NDCG@50 | 0.1364 | 0.0812 | -5.52 | [-5.99, -5.08] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): not shown

Invalid SIDs: 178575 of 226650 beams (78.79%), 74.12% of top-10 beams; rows with one in the top 10: 4229; top-1 invalid: 2925.

## gr_table vs evaluate.py

# MiniOneRec comparison: Industrial_and_Scientific, 4533 of 4533 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 0, reference 0. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0858 | 0.0841 | -0.18 | [-0.46, +0.11] |
| HR@3 | 0.1132 | 0.1112 | -0.20 | [-0.60, +0.20] |
| HR@5 | 0.1328 | 0.1297 | -0.31 | [-0.75, +0.15] |
| HR@10 | 0.1582 | 0.1586 | +0.04 | [-0.46, +0.55] |
| HR@20 | 0.1926 | 0.1877 | -0.49 | [-1.06, +0.07] |
| HR@50 | 0.2442 | 0.2433 | -0.09 | [-0.71, +0.51] |
| NDCG@1 | 0.0858 | 0.0841 | -0.18 | [-0.46, +0.11] |
| NDCG@3 | 0.1014 | 0.0995 | -0.20 | [-0.47, +0.08] |
| NDCG@5 | 0.1095 | 0.1072 | -0.23 | [-0.50, +0.03] |
| NDCG@10 | 0.1176 | 0.1166 | -0.10 | [-0.35, +0.16] |
| NDCG@20 | 0.1262 | 0.1240 | -0.23 | [-0.47, +0.01] |
| NDCG@50 | 0.1364 | 0.1350 | -0.14 | [-0.37, +0.08] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes

Invalid SIDs: 0 of 226650 beams (0.00%), 0.00% of top-10 beams; rows with one in the top 10: 0; top-1 invalid: 0.

## gr_none (candidate) vs native (reference)

# MiniOneRec comparison: Industrial_and_Scientific, 4533 of 4533 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 178315, reference 178575. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0432 | 0.0435 | +0.02 | [-0.04, +0.11] |
| HR@3 | 0.0684 | 0.0690 | +0.07 | [-0.02, +0.18] |
| HR@5 | 0.0871 | 0.0874 | +0.02 | [-0.09, +0.13] |
| HR@10 | 0.1057 | 0.1061 | +0.04 | [+0.00, +0.11] |
| HR@20 | 0.1244 | 0.1246 | +0.02 | [-0.07, +0.13] |
| HR@50 | 0.1498 | 0.1507 | +0.09 | [-0.02, +0.22] |
| NDCG@1 | 0.0432 | 0.0435 | +0.02 | [-0.04, +0.09] |
| NDCG@3 | 0.0577 | 0.0582 | +0.04 | [-0.01, +0.10] |
| NDCG@5 | 0.0656 | 0.0658 | +0.03 | [-0.03, +0.08] |
| NDCG@10 | 0.0715 | 0.0718 | +0.03 | [-0.01, +0.07] |
| NDCG@20 | 0.0762 | 0.0764 | +0.02 | [-0.01, +0.06] |
| NDCG@50 | 0.0812 | 0.0815 | +0.04 | [-0.00, +0.07] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes

Agreement gr_none vs native on 4533 rows: top-10 sets equal 3579, top-10 lists equal 1495, top-1 equal 4412, mean top-10 overlap 0.978, top-50 sets equal 1189; shared beams 221751, mean abs score gap 0.037343151008648635.

## gr_table (candidate) vs gr_none (reference)

# MiniOneRec comparison: Industrial_and_Scientific, 4533 of 4533 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 0, reference 178315. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0435 | 0.0841 | +4.06 | [+3.46, +4.65] |
| HR@3 | 0.0690 | 0.1112 | +4.21 | [+3.64, +4.81] |
| HR@5 | 0.0874 | 0.1297 | +4.24 | [+3.64, +4.83] |
| HR@10 | 0.1061 | 0.1586 | +5.25 | [+4.59, +5.91] |
| HR@20 | 0.1246 | 0.1877 | +6.31 | [+5.58, +7.06] |
| HR@50 | 0.1507 | 0.2433 | +9.27 | [+8.43, +10.13] |
| NDCG@1 | 0.0435 | 0.0841 | +4.06 | [+3.46, +4.65] |
| NDCG@3 | 0.0582 | 0.0995 | +4.13 | [+3.60, +4.68] |
| NDCG@5 | 0.0658 | 0.1072 | +4.14 | [+3.65, +4.64] |
| NDCG@10 | 0.0718 | 0.1166 | +4.48 | [+4.01, +4.96] |
| NDCG@20 | 0.0764 | 0.1240 | +4.75 | [+4.29, +5.22] |
| NDCG@50 | 0.0815 | 0.1350 | +5.34 | [+4.90, +5.80] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes

Agreement gr_table vs gr_none on 4533 rows: top-10 sets equal 164, top-10 lists equal 114, top-1 equal 1505, mean top-10 overlap 0.248, top-50 sets equal 0; shared beams 46700, mean abs score gap 0.7281774247535036.

## gr_table (candidate) vs native (reference)

# MiniOneRec comparison: Industrial_and_Scientific, 4533 of 4533 reference rows paired

Differences are in percentage points, candidate minus reference; intervals are 95% percentile bootstrap (10,000 resamples) of the paired differences. Invalid SIDs over all beams: candidate 0, reference 178575. Fewest beams in any row: candidate 50, reference 50.

| Metric | Reference | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- |
| HR@1 | 0.0432 | 0.0841 | +4.08 | [+3.51, +4.68] |
| HR@3 | 0.0684 | 0.1112 | +4.28 | [+3.68, +4.90] |
| HR@5 | 0.0871 | 0.1297 | +4.26 | [+3.66, +4.85] |
| HR@10 | 0.1057 | 0.1586 | +5.29 | [+4.63, +5.96] |
| HR@20 | 0.1244 | 0.1877 | +6.33 | [+5.63, +7.06] |
| HR@50 | 0.1498 | 0.2433 | +9.35 | [+8.52, +10.21] |
| NDCG@1 | 0.0432 | 0.0841 | +4.08 | [+3.51, +4.68] |
| NDCG@3 | 0.0577 | 0.0995 | +4.17 | [+3.64, +4.72] |
| NDCG@5 | 0.0656 | 0.1072 | +4.16 | [+3.67, +4.66] |
| NDCG@10 | 0.0715 | 0.1166 | +4.51 | [+4.04, +4.99] |
| NDCG@20 | 0.0762 | 0.1240 | +4.78 | [+4.32, +5.24] |
| NDCG@50 | 0.0812 | 0.1350 | +5.38 | [+4.93, +5.84] |

No worse than the reference at K=10 by more than 0.5 points (lower 95% bounds of the HR@10 and NDCG@10 differences both above -0.5): yes

Agreement gr_table vs native on 4533 rows: top-10 sets equal 155, top-10 lists equal 86, top-1 equal 1496, mean top-10 overlap 0.247, top-50 sets equal 0; shared beams 46412, mean abs score gap 0.7306246473337963.

