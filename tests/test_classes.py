from object_detection_format import Coco80Class, Coco90Class, Objects365Class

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
