from typing import override

from ..dataset_class import DatasetClass
from .coco90 import Coco90Class


class Coco80Class(DatasetClass):
    """
    The 80 object classes of Microsoft COCO numbered 0 to 79 without gaps, as most detection models output them.

    The dataset itself numbers the same classes differently: ``Coco80Class.PERSON`` is 0 and ``Coco90Class.PERSON`` is 1.
    The order is that of the ``categories`` in ``instances_val2017.json``. Further names of a class, from Darknet
    ``data/coco.names``, are aliases of its member, such as ``MOTORBIKE``.
    """

    PERSON = 0
    BICYCLE = 1
    CAR = 2
    MOTORCYCLE = 3
    MOTORBIKE = 3
    AIRPLANE = 4
    AEROPLANE = 4
    BUS = 5
    TRAIN = 6
    TRUCK = 7
    BOAT = 8
    TRAFFIC_LIGHT = 9
    FIRE_HYDRANT = 10
    STOP_SIGN = 11
    PARKING_METER = 12
    BENCH = 13
    BIRD = 14
    CAT = 15
    DOG = 16
    HORSE = 17
    SHEEP = 18
    COW = 19
    ELEPHANT = 20
    BEAR = 21
    ZEBRA = 22
    GIRAFFE = 23
    BACKPACK = 24
    UMBRELLA = 25
    HANDBAG = 26
    TIE = 27
    SUITCASE = 28
    FRISBEE = 29
    SKIS = 30
    SNOWBOARD = 31
    SPORTS_BALL = 32
    KITE = 33
    BASEBALL_BAT = 34
    BASEBALL_GLOVE = 35
    SKATEBOARD = 36
    SURFBOARD = 37
    TENNIS_RACKET = 38
    BOTTLE = 39
    WINE_GLASS = 40
    CUP = 41
    FORK = 42
    KNIFE = 43
    SPOON = 44
    BOWL = 45
    BANANA = 46
    APPLE = 47
    SANDWICH = 48
    ORANGE = 49
    BROCCOLI = 50
    CARROT = 51
    HOT_DOG = 52
    PIZZA = 53
    DONUT = 54
    CAKE = 55
    CHAIR = 56
    COUCH = 57
    SOFA = 57
    POTTED_PLANT = 58
    POTTEDPLANT = 58
    BED = 59
    DINING_TABLE = 60
    DININGTABLE = 60
    TOILET = 61
    TV = 62
    TVMONITOR = 62
    LAPTOP = 63
    MOUSE = 64
    REMOTE = 65
    KEYBOARD = 66
    CELL_PHONE = 67
    MICROWAVE = 68
    OVEN = 69
    TOASTER = 70
    SINK = 71
    REFRIGERATOR = 72
    BOOK = 73
    CLOCK = 74
    VASE = 75
    SCISSORS = 76
    TEDDY_BEAR = 77
    HAIR_DRIER = 78
    TOOTHBRUSH = 79

    @property
    def coco90(self) -> Coco90Class:
        """
        The same class in the numbering of the dataset, e.g. for a COCO result file.

        Returns
        -------
        Coco90Class
            Member of the same name.
        """
        return Coco90Class[self.name]

    @property
    @override
    def category_id(self) -> int:
        """
        Number of the class in COCO files.

        Returns
        -------
        int
            Value of ``coco90``.
        """
        return self.coco90.value
