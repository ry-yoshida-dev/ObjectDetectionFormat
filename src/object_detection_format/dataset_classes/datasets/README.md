# datasets

## Overview

One enum per class numbering of a public dataset.

COCO has two numberings, and mixing them up selects the wrong classes: models usually output `Coco80Class` (0 to 79), while COCO annotation and result files use `Coco90Class` (1 to 90, ten of them unused).

## Components

| Component | Description |
| --------- | ----------- |
| [coco80.py](./coco80.py) | `Coco80Class`: the 80 COCO classes numbered without gaps, as models output them; `coco90` gives the dataset's number. |
| [coco90.py](./coco90.py) | `Coco90Class`: the numbers COCO files use. |
| [objects365.py](./objects365.py) | `Objects365Class`: the 365 classes of Objects365 v2 as models output them; its files use the number plus 1. |
| [person.py](./person.py) | `PersonClass`: the single class of detectors that find people only. |
