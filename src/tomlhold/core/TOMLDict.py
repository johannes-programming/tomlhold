"""Provide the TOMLDict class for holding TOML table data."""

from __future__ import annotations

__all__: list[str] = ["TOMLDict"]

import io
import tomllib
from decimal import Decimal
from typing import TYPE_CHECKING, Any, Self, TypeVar, overload

import datahold
import tomli_w
from frozendict import frozendict

from .._utils.funcs import gendict

if TYPE_CHECKING:
    import io
    from collections import abc

    from datahold.typing.SupportsKeysAndGetitem import SupportsKeysAndGetitem
    from typing_extensions import TypeAliasType

    Data = TypeAliasType(
        "Data",
        SupportsKeysAndGetitem[object, Any] | abc.Iterable[tuple[object, Any]],
    )
    Default = TypeVar("Default")


class TOMLDict(datahold.HoldDict[str, Any]):
    """Represent TOML table."""

    @property
    def data(self: Self, /) -> frozendict[str, Any]:
        """Return the held dictionary data."""
        return self._data

    @data.setter
    def data(
        self: Self,
        value: Data,
        /,
    ) -> None:
        """Set the held dictionary data from keys and values."""
        self._data = frozendict(gendict(value, dump=False))

    def dump(self: Self, stream: Any, /, **kwargs: Any) -> None:
        """Dump the data into a byte stream."""
        data_: dict[str, Any]
        data_ = dict(gendict(self._data, dump=True))
        tomli_w.dump(data_, stream, **kwargs)

    def dumpintofile(self: Self, file: str, /, **kwargs: Any) -> None:
        """Dump the data into a file."""
        stream: io.BufferedWriter
        with open(file, "wb") as stream:
            self.dump(stream, **kwargs)

    def dumps(self: Self, /, **kwargs: Any) -> str:
        """Dump the data as a string."""
        data_: dict[str, Any]
        data_ = dict(gendict(self._data, dump=True))
        return tomli_w.dumps(data_, **kwargs)

    @classmethod
    def load(cls: type[Self], stream: Any, /) -> Self:
        """Load data from a byte stream."""
        return cls(tomllib.load(stream, parse_float=Decimal))

    @classmethod
    def loadfromfile(cls: type[Self], file: str, /) -> Self:
        """Load data from a file."""
        stream: io.BufferedReader
        with open(file, "rb") as stream:
            return cls.load(stream)

    @classmethod
    def loads(cls: type[Self], string: str, /) -> Self:
        """Load data from a string."""
        return cls(tomllib.loads(string, parse_float=Decimal))

    @overload
    def setdefault(self: Self, key: object, default: None = None, /) -> Any:
        """Set default."""

    @overload
    def setdefault(self: Self, key: object, default: Any, /) -> Any:
        """Set default."""

    def setdefault(self: Self, key: object, default: Any = None, /) -> Any:
        """Set default."""
        data: dict[str, Any]
        x: str
        x = str(key)
        try:
            return self[x]
        except KeyError:
            pass
        data = self.data
        data[x] = default
        self.data = data
        return self[x]
