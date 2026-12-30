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
And after this step I identified 0 mean helmet and 1 mean no helmet. U can also see that from this outputs

After, I executed `box_stats.py`.
I check few details and got some outliers values and I also checked that with drawing classes on images. and saved that results
in `outputs/eda/Dtaset-3_outliers`.

    Here that I got results from that : 
        Total boxes checked : 120279
        Broken boxes : 0
        Min area : ('part2_002045_jpg.rf.db4af540bb755e2ca2142bf5e84d2884.txt', 0.9999999999999432)
        Max area : ('part2_000286_jpg.rf.124620ab8b69ff0879a17da9d8d10011.txt', 391869.75)
        Avg : 2618.917464810981
        Area q1 : 219.99999999999986
        Area q3 : 1246.0
        IQR : 1026.0000000000002
        Lower fence : -1319.0000000000007
        Upper fence : 2785.0000000000005

        Top 5 biggest outliers : [('part2_000286_jpg.rf.124620ab8b69ff0879a17da9d8d10011.txt', 391869.75, 'big outlier'), ('000390_jpg.rf.4a3f4de8a5524e65dd4c6acf96fc5a0e.txt', 337700.0, 'big outlier'), ('part2_001074_jpg.rf.ff3b52621fd0f7edfdf4f4487bdc458f.txt', 319770.0, 'big outlier'), ('001008_jpg.rf.0eb41fa87f5ce35060f19b2f1322a0c3.txt', 312492.5, 'big outlier'), ('001199_jpg.rf.bcc59dedbd40b3fafbd8ce8fdb26b621.txt', 307296.0, 'big outlier')]

        Top 5 smallest outliers : [('PartB_00123_jpg.rf.c0b25853bb4122885519182f087cabd4.txt', 2786.7499999999977, 'big outlier'), ('PartB_02090_jpg.rf.090d843c443e31cbdd160f7323109752.txt', 2786.75, 'big outlier'), ('000404_jpg.rf.9307d43d9fe1e07e3705623d1cf44f6d.txt', 2787.9999999999964, 'big outlier'), ('PartB_02286_jpg.rf.0f1e71b8a2c489e68beb0780f065d721.txt', 2787.9999999999977, 'big outlier'), ('000682_jpg.rf.b3eb95b916adad7280f24d790315f9ef.txt', 2788.0, 'big outlier')]

        Tiny boxes < 5 : 80
        Tiny boxes < 8 : 8088

As the final eda check I analized size of images `src/eda/images_size_analyze.py`.
    These are I got values :
            Images sizes : 
            640x640 : 7542

        Boxes per image analyzing...
            Min : 0
            Max : 149
            Avg : 1.1930522407849378
Output plot graph saved in `outputs/eda/boxes_per_image-Dataset-3.png`.
And in here I ignored person labels/boxes.

So our EDA check and analyzes are done :)