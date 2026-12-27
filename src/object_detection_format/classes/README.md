# classes

## Overview

The object classes of public detection datasets and their numbers, as plain `IntEnum`s.

COCO has two numberings, and mixing them up selects the wrong classes: models usually output `Coco80Class` (0 to 79), while COCO annotation and result files use `Coco90Class` (1 to 90, ten of them unused).

## Components

| Component | Description |
| --------- | ----------- |
| [coco80_class.py](./coco80_class.py) | `Coco80Class`: the 80 COCO classes numbered without gaps, as models output them; `coco90` gives the dataset's number. |
| [coco90_class.py](./coco90_class.py) | `Coco90Class`: the numbers COCO files use. |
| [objects365_class.py](./objects365_class.py) | `Objects365Class`: the 365 classes of Objects365 v2 as models output them; its files use the number plus 1. |

## Examples

```python
is_person = class_indices == Coco80Class.PERSON
category_id = Coco80Class.STOP_SIGN.coco90  # Coco90Class.STOP_SIGN, 13
Coco80Class.MOTORBIKE is Coco80Class.MOTORCYCLE  # True
```
