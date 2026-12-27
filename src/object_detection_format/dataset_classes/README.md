# dataset_classes

## Overview

The object classes of public detection datasets and their numbers, as enums deriving from `DatasetClass`.

COCO has two numberings, and mixing them up selects the wrong classes: models usually output `Coco80Class` (0 to 79), while COCO annotation and result files use `Coco90Class` (1 to 90, ten of them unused).

## Components

| Component | Description |
| --------- | ----------- |
| [coco80.py](./coco80.py) | `Coco80Class`: the 80 COCO classes numbered without gaps, as models output them; `coco90` gives the dataset's number. |
| [coco90.py](./coco90.py) | `Coco90Class`: the numbers COCO files use. |
| [objects365.py](./objects365.py) | `Objects365Class`: the 365 classes of Objects365 v2 as models output them; its files use the number plus 1. |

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
