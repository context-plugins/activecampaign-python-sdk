from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .match_data_do import MatchDataDo, MatchDataDoDict


class MatchResponseRootDo(SdkBaseModel):
    data: Optional[list[MatchDataDo]] = UNSET


class MatchResponseRootDoDict(TypedDict):
    data: NotRequired[list[MatchDataDoDict]]
