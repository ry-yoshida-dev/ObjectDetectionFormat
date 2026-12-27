# object_detection_format

## Overview

Format-independent annotation model, writers serializing it into detection formats, and the class numbers of public datasets.

## Components

| Component | Description |
| --------- | ----------- |
| [annotation/](./annotation/README.md) | Validated boxes, objects, images and the dataset with its class list. |
| [dataset_class.py](./dataset_class.py) | `DatasetClass`: base of the enums below, with names to show, lookup by name and the numbers dataset files use. |
| [dataset_classes/](./dataset_classes/README.md) | `Coco80Class`, `Coco90Class` and `Objects365Class`: the classes of public datasets. |
| [writer/](./writer/README.md) | Writers for COCO, YOLO, Pascal VOC, LabelMe and Create ML, and the `AnnotationFormat` enum. |
