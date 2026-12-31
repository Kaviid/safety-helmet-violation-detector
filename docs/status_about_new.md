## Model Comparison: YOLO26x vs YOLO26s

I compared YOLO26x and YOLO26s on the same dataset using their confusion matrices.

- **Detections:** YOLO26x found more `helmet` (1,841 vs 1,827) and more `no_helmet` (23,508 vs 23,440) instances.
- **Dangerous errors:** YOLO26x misclassified fewer `no_helmet` workers as `helmet` (37 vs 48) and missed fewer overall (561 vs 618).
- **False alarms:** YOLO26x produced 8,409 fewer background false alarms in total (6,052 vs 7,863 for `helmet`, and 50,417 vs 57,015 for `no_helmet`).

**Decision:** **YOLO26x** is better overall with higher accuracy, fewer missed violations, and significantly fewer false alarms. The trade-off is a larger model size and slower inference speed (~20.2 ms vs ~4.2 ms), which is still fast enough for real-time use.