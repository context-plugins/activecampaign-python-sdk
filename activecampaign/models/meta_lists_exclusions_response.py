from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class MetaListsExclusionsResponse(SdkBaseModel):
    total: int = 0


class MetaListsExclusionsResponseDict(TypedDict):
    total: NotRequired[int]
