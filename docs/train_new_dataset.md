I plane to train model with Dataset-3 `data/raw/Dataset-3`

First I run `src/eda/class_count.py` and get details:
    Total images : 7542
    Label files  : 7542
    Empty files : 0
    Total boxes : 120279
    0 : 8998
    1 : 111281

Then I check few classes with drawing on images. run `src/eda/draw_boxes.py`.
I saved that results in `outputs/eda/dataset-3`.

After, I executed `box_stats.py`.
I check few details and got some outliers values and I also checked that with drawing classes on images. and saved that results
in `outputs/eda/Dtaset-3_outliers`.



