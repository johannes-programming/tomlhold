"""Provide generator and value conversion utilities for TOML data."""

from __future__ import annotations

__all__: list[str] = ["gendict", "genlist", "getvalue"]

import operator
from collections import abc
from datetime import UTC, date, datetime, time, timedelta
from decimal import Decimal
from typing import Any


def gendict(
    data: Any, /, *, dump: bool = False
) -> abc.Generator[tuple[str, Any], None, None]:
    """Generate string-keyed items from mapping data for TOML."""
    x: abc.Hashable
    y: Any
    for x, y in dict(data).items():
        yield getstr(x), getvalue(y, dump=dump)


def genlist(
    data: abc.Iterable[Any], /, *, dump: bool = False
) -> abc.Generator[Any, None, None]:
    """Generate processed items from iterable data for TOML."""
    x: Any
    for x in data:
        yield getvalue(x, dump=dump)


def getdatetime(value: datetime, /) -> datetime:
    """Return a plain datetime, converting sub-minute offsets to UTC."""
    offset: timedelta | None
    result: datetime
    result = datetime.combine(value.date(), value.timetz())
    offset = result.utcoffset()
    if offset is not None and offset % timedelta(minutes=1):
        result = result.astimezone(UTC)
    return datetime(
        year=result.year,
        month=result.month,
        day=result.day,
        hour=result.hour,
        minute=result.minute,
        second=result.second,
        microsecond=result.microsecond,
        tzinfo=result.tzinfo,
        fold=result.fold,
    )


def getstr(value: object, /) -> str:
    ans: str
    ans = str(value)
    ans.encode("utf-8")
    return ans


def getvalue(value: Any, /, *, dump: bool = False) -> Any:
    """Return a TOML value."""
    str_ans: str
    if value is None:
        return Decimal("nan")
    if isinstance(value, abc.Mapping):
        if dump:
            return dict(gendict(value, dump=dump))
        # The style guide prefers all imports at the top level of modules.
        # Compliance is impossible here because moving these imports to the
        # module top level would create a circular import with TOMLDict and
        # TOMLList causing import time failure before function execution.
        from ..core.TOMLDict import TOMLDict

        return TOMLDict(value)
    if isinstance(value, str):
        return getstr(value)
    if isinstance(value, abc.Sequence):
        if dump:
            return list(genlist(value, dump=dump))
        from ..core.TOMLList import TOMLList

        return TOMLList(value)
    if isinstance(value, bool):
        return bool(value)
    if isinstance(value, int):
        return operator.index(value)
    if isinstance(value, datetime):
        return getdatetime(value)
    if isinstance(value, date):
        return date(
            year=value.year,
            month=value.month,
            day=value.day,
        )
    if isinstance(value, time):
        return time(
            hour=value.hour,
            minute=value.minute,
            second=value.second,
            microsecond=value.microsecond,
        )
    return Decimal(value)
