import re
from collections.abc import Iterable
from enum import IntEnum
from typing import Self

import numpy as np
from array_type import Int64Array


class DatasetClass(IntEnum):
    """
    One object class of a public dataset, whose value is its number: the base of ``Coco80Class`` and the others.

    Names are matched by spelling them as a member: upper case, with every run of other characters as one ``_``. So
    ``"stop sign"``, ``"Stop Sign"`` and ``"stop_sign"`` all find ``STOP_SIGN``, and aliases are found too.
    """

    @property
    def label(self) -> str:
        """
        Name to show, read from the member name.

        Returns
        -------
        str
            Lower case with spaces, e.g. ``"traffic light"`` for ``TRAFFIC_LIGHT``.
        """
        return self.name.replace("_", " ").lower()

    @property
    def category_id(self) -> int:
        """
        Number of the class in the annotation files of the dataset.

        Returns
        -------
        int
            The value itself, unless the enum numbers the classes differently from the files.
        """
        return self.value

    @classmethod
    def labels(cls) -> tuple[str, ...]:
        """
        Name of every class, in order.

        Returns
        -------
        tuple[str, ...]
            ``label`` of every member.
        """
        return tuple(member.label for member in cls)

    @classmethod
    def category_ids(cls) -> Int64Array:
        """
        Number of every class in the files of the dataset, in order.

        For an enum numbered from 0 without gaps, ``category_ids()[class_indices]`` converts an array of its values.

        Returns
        -------
        Int64Array
            ``category_id`` of every member, shape (C,).
        """
        return np.array([member.category_id for member in cls], dtype=np.int64)

    @classmethod
    def find(cls, name: str) -> Self | None:
        """
        Find the class a name spells.

        Parameters
        ----------
        name : str
            Name in any case and with any separators, or an alias.

        Returns
        -------
        Self | None
            The class, or None when no member has the name.
        """
        return cls.__members__.get(re.sub(r"[^0-9A-Z]+", "_", name.upper()).strip("_"))

    @classmethod
    def indices_of(cls, names: Iterable[str]) -> Int64Array:
        """
        Find the values of several classes, e.g. to select them with ``np.isin``.

        Parameters
        ----------
        names : Iterable[str]
            Names as ``find`` takes them.

        Returns
        -------
        Int64Array
            Value of each class, in the given order, shape (N,).

        Raises
        ------
        KeyError
            If a name matches no class.
        """
        name_list: list[str] = list(names)
        members: list[DatasetClass | None] = [cls.find(name) for name in name_list]
        unknown: list[str] = [name for name, member in zip(name_list, members, strict=True) if member is None]
        if unknown:
            raise KeyError(f"{cls.__name__} has no classes named {unknown}.")
        return np.array(members, dtype=np.int64)
