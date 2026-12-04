from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Submitdata(SdkBaseModel):
    url: Optional[str] = UNSET


class SubmitdataDict(TypedDict):
    url: NotRequired[str]
