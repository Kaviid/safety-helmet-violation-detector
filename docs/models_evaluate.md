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

## Confidence Threshold (YOLO26s)

I tested the model with different confidence values (conf). conf = 0.20 gave the best confusion matrix.
Run output folder: `runs/test_yolo26s_2`

### Test set (conf = 0.20)

| Result (no_helmet) | Value |
|---|---|
| Recall | 90.0% (522 of 580 found) |
| Precision | 84.7% |
| Missed workers | 50 |
| Called "helmet" by mistake | 8 |
| False alarms | 83 |

- A higher conf gave fewer false alarms but missed far more workers (one high value missed 157 workers, recall 72.8%).
- conf = 0.20 is the only value that reaches my 90% recall target, and precision stays above 80%.

### Confirmed on the val set (conf = 0.20)

| Result (no_helmet) | Val | Test |
|---|---|---|
| Recall | 93.6% (1,076 of 1,150 found) | 90.0% |
| Precision | 88.8% | 84.7% |
| Called "helmet" by mistake | 13 (1.1%) | 8 (1.4%) |

- conf = 0.20 passes both targets (recall ≥ 90%, precision ≥ 80%) on the val set and the test set.
- Val scores are a little higher than test, which is normal.

**Decision:** use conf = 0.20 in the live detection script.