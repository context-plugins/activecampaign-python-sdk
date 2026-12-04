from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksDealStage(SdkBaseModel):
    group: Optional[str] = UNSET


class LinksDealStageDict(TypedDict):
    group: NotRequired[str]
