from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source import Source, SourceDict


class ErrorActiveCampaignApiV3TasksApi(SdkBaseModel):
    title: Optional[str] = UNSET
    detail: Optional[str] = UNSET
    code: Optional[str] = UNSET
    error: Optional[str] = UNSET
    source: Optional[Source] = UNSET


class ErrorActiveCampaignApiV3TasksApiDict(TypedDict):
    title: NotRequired[str]
    detail: NotRequired[str]
    code: NotRequired[str]
    error: NotRequired[str]
    source: NotRequired[SourceDict]
