from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..enums.blank_enum import BlankEnumOrStr
from ..enums.time_window_type_enum import TimeWindowTypeEnumOrStr

TimeWindowType: TypeAlias = Annotated[
    TimeWindowTypeEnumOrStr | BlankEnumOrStr | Unknown, Field(union_mode="left_to_right")
]

TimeWindowTypeDict: TypeAlias = TimeWindowTypeEnumOrStr | BlankEnumOrStr
