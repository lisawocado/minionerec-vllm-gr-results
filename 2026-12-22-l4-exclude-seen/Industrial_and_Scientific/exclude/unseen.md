# MiniOneRec, unseen items: Industrial_and_Scientific, 4533 rows

How much each side recommends that is already in the user's history (by SID):

| Side | First item | Top 10 | Rows with one in the top 10 | Fewest beams left |
| --- | --- | --- | --- | --- |
| Reference | 14.6% | 5.2% | 36.0% | 40 |
| Candidate | 0.0% | 0.0% | 0.0% | 50 |

The 4318 rows whose target is not in the history, scored as returned and with seen SIDs removed. The difference is candidate minus reference with seen SIDs removed, in percentage points, with its 95% interval:

| Metric | Reference as returned | Reference | Candidate as returned | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- | --- | --- |
| HR@1 | 0.0440 | 0.0459 | 0.0477 | 0.0477 | +0.19 | [-0.12, +0.49] |
| HR@3 | 0.0716 | 0.0734 | 0.0797 | 0.0797 | +0.63 | [+0.25, +1.02] |
| HR@5 | 0.0919 | 0.0938 | 0.0991 | 0.0991 | +0.53 | [+0.12, +0.97] |
| HR@10 | 0.1183 | 0.1197 | 0.1246 | 0.1246 | +0.49 | [-0.02, +1.00] |
| HR@20 | 0.1540 | 0.1552 | 0.1545 | 0.1545 | -0.07 | [-0.65, +0.51] |
| NDCG@1 | 0.0440 | 0.0459 | 0.0477 | 0.0477 | +0.19 | [-0.12, +0.49] |
| NDCG@3 | 0.0597 | 0.0616 | 0.0656 | 0.0656 | +0.40 | [+0.13, +0.68] |
| NDCG@5 | 0.0681 | 0.0700 | 0.0737 | 0.0737 | +0.37 | [+0.12, +0.65] |
| NDCG@10 | 0.0764 | 0.0782 | 0.0819 | 0.0819 | +0.37 | [+0.11, +0.64] |
| NDCG@20 | 0.0854 | 0.0871 | 0.0894 | 0.0894 | +0.23 | [-0.02, +0.48] |
