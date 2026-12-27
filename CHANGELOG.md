# Changelog

## [0.3.0] - 2026-12-27

### Added

- `PersonClass`, the single class of detectors trained to find people only.

### Changed

- `DatasetClass` is in `dataset_classes/base.py` and the enums are in `dataset_classes/datasets/`. Names imported from `object_detection_format` are unchanged.

## [0.2.0] - 2026-12-27

### Added

- `DatasetClass`, the base of `Coco80Class`, `Coco90Class` and `Objects365Class`: `label`, `category_id`, `labels()`, `category_ids()`, `find(name)` and `indices_of(names)`.

### Changed

- The enums are in `dataset_classes/`; names imported from `object_detection_format` are unchanged.

## [0.1.1] - 2026-12-27

### Changed

- Modules are named without repeating their folder, such as `classes/coco80.py`. Names imported from `object_detection_format` are unchanged.

## [0.1.0] - 2026-12-27

### Added

- `Coco80Class`, `Coco90Class` and `Objects365Class`: the class numbers of COCO, in the numbering of models and in that of the dataset, and of Objects365.
