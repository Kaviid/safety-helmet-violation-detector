# Training

## What happens during training?
For each batch of images:

1. **Forward pass:** The model looks at an image and makes its guess.
   - Example: "There's a head at (100, 50), and I think it's a helmet."
   - It's called "forward" because the image goes forward through the layers, from input to output.

2. **Loss:** The model's guess is compared with the actual answer (the label).
   - The loss is one number that says how wrong the guess was.
   - Box a bit off + wrong class → big loss
   - Box almost perfect + right class → small loss
   - **The goal of training is to make the loss as small as possible.**

3. **Backpropagation:** Find out what caused the mistake.
   - The model has millions of weights (filter numbers). Which ones caused the wrong answer?
   - Backpropagation goes backwards through the layers (output → input) and works out, for each weight: "If I change you a little, does the loss go up or down, and by how much?"
   - This "which direction + how much" for each weight is called its **gradient**.

4. **Gradient descent:** Change each weight a tiny bit in the direction that lowers the loss.
   - The **learning rate** controls how big each step is. Too big → it jumps around. Too small → training is very slow.

*Repeat thousands of times → the predictions get better.*

## Experiment Log

### Summary Comparison

| Run Name | Model | Dataset | Epochs | Batch | Train Time | Size | Inference | mAP50 (all) | mAP50-95 (all) | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `baseline_yolo26n` | YOLO26n | `kaggle_v1.yaml` | 50 | 16 | ~40 min | 5.5 MB | 2.1 ms | 0.953 | 0.632 | Baseline |
| `yolo26s_640` | YOLO26s | `kaggle_v1.yaml` | 50 | 16 | ~58 min | 20.3 MB | 4.2 ms | 0.960 | 0.641 | **Best on v1** |
| `yolo26s_640_e100` | YOLO26s | `kaggle_v1.yaml` | 100 | 16 | 1h 54m | 20.3 MB | 4.2 ms | 0.961 | 0.640 | Dropped (overfit) |
| `yolo26x_640` | YOLO26x | `Dataset-3_v1.yaml` | 100 | 4 | 12.1 hrs | 118.3 MB | 20.2 ms | 0.943 | 0.588 | Latest run |

*Hardware: NVIDIA GeForce RTX 4050 Laptop (6 GB VRAM), `imgsz=640`, `device=0`, `seed=42`.*

### Run Notes

#### `yolo26x_640` (YOLO26x, 100 epochs)
- **Settings:** `configs/Dataset-3_v1.yaml`, `batch=4`, `workers=2`, `amp=True`, `cache=False`
- **Metrics (1,508 val images, 26,041 instances):**
  - `all`: P 0.933 | R 0.912 | mAP50 **0.943** | mAP50-95 **0.588**
  - `helmet` (1,935 inst.): P 0.930 | R 0.904 | mAP50 0.933 | mAP50-95 0.685
  - `no_helmet` (24,106 inst.): P 0.936 | R 0.920 | mAP50 0.953 | mAP50-95 0.492
  
- **Takeaway:** Strong mAP50 and ~46 FPS inference (20.2 ms + 1.4 ms pre/post) on RTX 4050. Lower `mAP50-95` on `no_helmet` is likely due to heavy class imbalance and looser/crowded head boxes.