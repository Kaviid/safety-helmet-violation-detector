We don't need any converting because already dataset have YOLO format.

## Train / Val / Test Split
Run : `python src/preprocessing/split_dataset.py`

    Random split with seed 42 (70 / 20 / 10).
  
    train : 5279
    val : 1508
    test : 755

    Check split dataset classes balance...
    In here 0 mean Helmet and 1 mean No helmet

        train : 0 - 6129
        train : 1 - 76147

        val : 0 - 1935
        val : 1 - 24106

        test : 0 - 934
        test : 1 - 11028

## Dataset Config (data.yaml)
Run : `python src/preprocessing/make_data_yaml.py`
    Created Dataset-3_v1.yaml in config folder.
  
## Verify YOLO Labels
Run : `python src/preprocessing/verify_labels.py`

    I drew the converted YOLO labels back onto random train images.
    Boxes sit correctly on the heads for both classes (helmet = green, no_helmet = red).
    The XML to YOLO conversion is correct.
    Known limitation: some images have mirrored edges with upside-down heads. Boxes there are bigger than 5 px, so they were kept. This is mild noise and I accept it for v1.