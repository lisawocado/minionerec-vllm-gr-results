# MiniOneRec, unseen items: Office_Products, 4866 rows

How much each side recommends that is already in the user's history (by SID):

| Side | First item | Top 10 | Rows with one in the top 10 | Fewest beams left |
| --- | --- | --- | --- | --- |
| Reference | 25.2% | 7.2% | 53.3% | 43 |
| Candidate | 0.0% | 0.0% | 0.0% | 50 |

The 4712 rows whose target is not in the history, scored as returned and with seen SIDs removed. The difference is candidate minus reference with seen SIDs removed, in percentage points, with its 95% interval:

| Metric | Reference as returned | Reference | Candidate as returned | Candidate | Diff (pt) | 95% CI (pt) |
| --- | --- | --- | --- | --- | --- | --- |
| HR@1 | 0.0728 | 0.0806 | 0.0853 | 0.0853 | +0.47 | [+0.13, +0.81] |
| HR@3 | 0.1031 | 0.1074 | 0.1106 | 0.1106 | +0.32 | [-0.13, +0.79] |
| HR@5 | 0.1171 | 0.1197 | 0.1252 | 0.1252 | +0.55 | [+0.02, +1.08] |
| HR@10 | 0.1360 | 0.1377 | 0.1488 | 0.1488 | +1.10 | [+0.55, +1.66] |
| HR@20 | 0.1619 | 0.1643 | 0.1747 | 0.1747 | +1.04 | [+0.38, +1.72] |
| NDCG@1 | 0.0728 | 0.0806 | 0.0853 | 0.0853 | +0.47 | [+0.13, +0.81] |
| NDCG@3 | 0.0906 | 0.0963 | 0.1003 | 0.1003 | +0.40 | [+0.07, +0.76] |
| NDCG@5 | 0.0964 | 0.1014 | 0.1064 | 0.1064 | +0.50 | [+0.16, +0.85] |
| NDCG@10 | 0.1025 | 0.1071 | 0.1139 | 0.1139 | +0.67 | [+0.35, +1.00] |
| NDCG@20 | 0.1090 | 0.1138 | 0.1204 | 0.1204 | +0.66 | [+0.33, +0.97] |
