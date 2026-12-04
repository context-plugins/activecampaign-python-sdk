from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .match_all_data_do import MatchAllDataDo, MatchAllDataDoDict


class MatchAllResponseRootDo(SdkBaseModel):
    data: Optional[list[MatchAllDataDo]] = UNSET


class MatchAllResponseRootDoDict(TypedDict):
    data: NotRequired[list[MatchAllDataDoDict]]
