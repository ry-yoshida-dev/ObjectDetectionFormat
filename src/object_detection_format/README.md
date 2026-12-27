# object_detection_format

## Overview

Format-independent annotation model, writers serializing it into detection formats, and the class numbers of public datasets.

## Components

| Component | Description |
| --------- | ----------- |
| [annotation/](./annotation/README.md) | Validated boxes, objects, images and the dataset with its class list. |
| [dataset_classes/](./dataset_classes/README.md) | `Coco80Class`, `Coco90Class`, `Objects365Class` and `PersonClass`: the classes of public datasets, with their base `DatasetClass`. |
| [writer/](./writer/README.md) | Writers for COCO, YOLO, Pascal VOC, LabelMe and Create ML, and the `AnnotationFormat` enum. |
