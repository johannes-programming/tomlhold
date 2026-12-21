"""Provide the TOMLList class for holding TOML array data."""

from __future__ import annotations

__all__: list[str] = ["TOMLList"]


from typing import TYPE_CHECKING, Any, Self

import datahold

from .._utils.funcs import genlist

if TYPE_CHECKING:
    from collections import abc


class TOMLList(datahold.HoldList[Any]):
    """Represent TOML array."""

    __slots__ = ()

    @property
    def data(self: Self, /) -> tuple[Any, ...]:
        """Return the held list data as tuple."""
        return self._data

    @data.setter
    def data(self: Self, value: abc.Iterable[Any], /) -> None:
        """Set the held list data from an iterable."""
        self._data = tuple(genlist(value, dump=False))
