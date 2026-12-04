from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksFieldValue(SdkBaseModel):
    owner: Optional[str] = UNSET
    field: Optional[str] = UNSET


class LinksFieldValueDict(TypedDict):
    owner: NotRequired[str]
    field: NotRequired[str]
