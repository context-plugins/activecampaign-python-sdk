from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksConfig(SdkBaseModel):
    owner: Optional[str] = UNSET


class LinksConfigDict(TypedDict):
    owner: NotRequired[str]
