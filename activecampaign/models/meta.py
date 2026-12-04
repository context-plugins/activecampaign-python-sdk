from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class Meta(SdkBaseModel):
    success: bool = True


class MetaDict(TypedDict):
    success: NotRequired[bool]
