# dataset_classes

## Overview

The object classes of public detection datasets and their numbers, as enums deriving from `DatasetClass`.

## Components

| Component | Description |
| --------- | ----------- |
| [base.py](./base.py) | `DatasetClass`: base of every enum, with names to show, lookup by name and the numbers dataset files use. |
| [datasets/](./datasets/README.md) | `Coco80Class`, `Coco90Class`, `Objects365Class` and `PersonClass`. |

## Examples

```python
is_person = class_indices == Coco80Class.PERSON
category_id = Coco80Class.STOP_SIGN.coco90  # Coco90Class.STOP_SIGN, 13
Coco80Class.MOTORBIKE is Coco80Class.MOTORCYCLE  # True
Coco80Class.STOP_SIGN.label  # "stop sign"
Coco80Class.find("Stop Sign")  # Coco80Class.STOP_SIGN
is_vehicle = np.isin(class_indices, Coco80Class.indices_of(["car", "bus", "truck"]))
category_ids = Coco80Class.category_ids()[class_indices]  # for a COCO result file
```
