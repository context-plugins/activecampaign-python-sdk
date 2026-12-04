from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Score(SdkBaseModel):
    reltype: Optional[str] = UNSET
    name: Optional[str] = UNSET
    descript: Optional[str] = UNSET
    status: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    mdate: Optional[str] = UNSET
    links: Optional[list[Any]] = UNSET
    id: Optional[str] = UNSET


class ScoreDict(TypedDict):
    reltype: NotRequired[str]
    name: NotRequired[str]
    descript: NotRequired[str]
    status: NotRequired[str]
    cdate: NotRequired[str]
    mdate: NotRequired[str]
    links: NotRequired[list[Any]]
    id: NotRequired[str]
