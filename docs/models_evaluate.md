# Let's talk abouth files that saved after run evaluate.
There are 12 files and here these are.
    BoxF1_curve.png
    BoxP_curve.png
    BoxPR_curve.png
    BoxR_curve.png
    confusion_matrix_normalized.png
    confusion_matrix.png
    val_batch0_labels.jpg
    val_batch0_pred.jpg
    val_batch1_labels.jpg
    val_batch1_pred.jpg
    val_batch2_labels.jpg
    val_batch2_pred.jpg

    **In here most important file is confusion_matrix.png**
        This show Raw counts of right and wrong predictions. and let's see how read our one as an example.
        Ex : `runs/test_yolo26n/confusion_matrix.png`

## Confidence Threshold Evaluation (YOLO26x - Test Set)

I tested three confidence thresholds (`0.15`, `0.20`, and `0.25`) on the test set to find the best balance for detecting `no_helmet` violations (targets: Recall ≥ 90%, Precision ≥ 80%).

- **conf = 0.15:** Highest recall (95.3%, 10,506 found), but precision dropped to 85.8% with 1,730 background false alarms and 19 `no_helmet` workers called `helmet`.
- **conf = 0.20:** Balanced recall (94.7%, 10,448 found) and precision (89.3%), with 1,252 background false alarms and 17 `no_helmet` workers called `helmet`.
- **conf = 0.25:** Still well above the recall target (93.9%, 10,359 found), with the highest precision (91.8%), lowest dangerous error (16 called `helmet`), and a 27% drop in background false alarms (919) compared to `0.20`.

**Decision:** I chose **`conf = 0.25`** because it meets both targets with the fewest false alarms and the lowest mistake rate. Results are saved in this folder.

Those results are in `runs/test_yolo26x_3`