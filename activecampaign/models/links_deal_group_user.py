from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksDealGroupUser(SdkBaseModel):
    deal_group: Optional[str] = Field(default=UNSET, alias="dealGroup")
    user: Optional[str] = UNSET


class LinksDealGroupUserDict(TypedDict):
    deal_group: NotRequired[str]
    user: NotRequired[str]
