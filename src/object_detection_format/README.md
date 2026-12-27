# object_detection_format

## Overview

Format-independent annotation model, writers serializing it into detection formats, and the class numbers of public datasets.

## Components

| Component | Description |
| --------- | ----------- |
| [annotation/](./annotation/README.md) | Validated boxes, objects, images and the dataset with its class list. |
| [classes/](./classes/README.md) | `Coco80Class`, `Coco90Class` and `Objects365Class`: the class numbers of public datasets. |
| [writer/](./writer/README.md) | Writers for COCO, YOLO, Pascal VOC, LabelMe and Create ML, and the `AnnotationFormat` enum. |
