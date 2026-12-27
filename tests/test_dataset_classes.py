import numpy as np
import pytest

from object_detection_format import Coco80Class, Coco90Class, DatasetClass, Objects365Class, PersonClass

UNUSED_COCO_NUMBERS = {12, 26, 29, 30, 45, 66, 68, 69, 71, 83}


def test_coco80_is_numbered_without_gaps() -> None:
    assert [member.value for member in Coco80Class] == list(range(80))


def test_coco90_holds_every_number_of_the_dataset() -> None:
    assert [member.value for member in Coco90Class] == list(range(1, 91))


def test_coco80_leaves_out_only_the_unused_numbers_and_keeps_the_order() -> None:
    used = [number for number in range(1, 91) if number not in UNUSED_COCO_NUMBERS]
    assert [member.coco90.value for member in Coco80Class] == used


def test_coco_numbers_known_from_the_dataset() -> None:
    assert (Coco80Class.PERSON, Coco90Class.PERSON) == (0, 1)
    assert (Coco80Class.STOP_SIGN, Coco90Class.STOP_SIGN) == (11, 13)
    assert (Coco80Class.TOOTHBRUSH, Coco90Class.TOOTHBRUSH) == (79, 90)
    assert Coco90Class["STREET_SIGN"] == 12


def test_other_spellings_are_the_same_member() -> None:
    assert Coco80Class["MOTORBIKE"] is Coco80Class.MOTORCYCLE
    assert Coco80Class.MOTORBIKE.coco90 is Coco90Class.MOTORCYCLE
    assert Objects365Class["MONITER_TV"] is Objects365Class.MONITOR_TV


def test_objects365_is_numbered_without_gaps() -> None:
    assert [member.value for member in Objects365Class] == list(range(365))
    assert (Objects365Class.PERSON, Objects365Class.TABLE_TENNIS) == (0, 364)


@pytest.mark.parametrize("name", ["stop sign", "Stop Sign", " stop_sign ", "STOP-SIGN"])
def test_find_ignores_case_and_separators(name: str) -> None:
    assert Coco80Class.find(name) is Coco80Class.STOP_SIGN


def test_find_knows_aliases_and_rejects_other_names() -> None:
    assert Coco80Class.find("motorbike") is Coco80Class.MOTORCYCLE
    assert Objects365Class.find("Moniter/TV") is Objects365Class.MONITOR_TV
    assert Coco80Class.find("street sign") is None


@pytest.mark.parametrize("classes", [Coco80Class, Coco90Class, Objects365Class])
def test_every_label_finds_its_class(classes: type[DatasetClass]) -> None:
    assert [classes.find(label) for label in classes.labels()] == list(classes)


def test_category_ids_convert_indices_to_the_numbers_of_the_files() -> None:
    indices = np.array([Coco80Class.PERSON, Coco80Class.STOP_SIGN])
    assert Coco80Class.category_ids()[indices].tolist() == [1, 13]
    assert Coco90Class.STOP_SIGN.category_id == 13
    assert Objects365Class.category_ids().tolist() == list(range(1, 366))


def test_indices_of_keeps_the_order_and_names_what_is_unknown() -> None:
    assert Coco80Class.indices_of(["truck", "person", "motorbike"]).tolist() == [7, 0, 3]
    assert Coco80Class.indices_of([]).shape == (0,)
    with pytest.raises(KeyError, match="unicorn"):
        _ = Coco80Class.indices_of(["person", "unicorn"])


def test_person_class_is_the_only_class_and_starts_at_zero() -> None:
    assert PersonClass.labels() == ("person",)
    assert PersonClass.category_ids().tolist() == [0]
    assert PersonClass.find("Person") is PersonClass.PERSON
