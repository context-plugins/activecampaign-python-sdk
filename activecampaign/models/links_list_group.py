from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksListGroup(SdkBaseModel):
    list_: Optional[str] = Field(default=UNSET, alias="list")
    group: Optional[str] = UNSET


class LinksListGroupDict(TypedDict):
    list_: NotRequired[str]
    group: NotRequired[str]
