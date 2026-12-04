from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetaContactAutomationsResponse(SdkBaseModel):
    total: Optional[str] = UNSET
    showcase_stats: Optional[list[Any]] = UNSET


class MetaContactAutomationsResponseDict(TypedDict):
    total: NotRequired[str]
    showcase_stats: NotRequired[list[Any]]
