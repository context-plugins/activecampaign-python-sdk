from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksGroupLimit(SdkBaseModel):
    group: Optional[str] = UNSET


class LinksGroupLimitDict(TypedDict):
    group: NotRequired[str]
