from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PersonalizationPersonalizationsResponse(SdkBaseModel):
    tag: Optional[str] = UNSET
    name: Optional[str] = UNSET
    format: Optional[str] = UNSET
    content: Optional[str] = UNSET
    listids: Optional[str] = UNSET
    userid: Optional[str] = UNSET
    links: Optional[list[Any]] = UNSET
    id: Optional[str] = UNSET


class PersonalizationPersonalizationsResponseDict(TypedDict):
    tag: NotRequired[str]
    name: NotRequired[str]
    format: NotRequired[str]
    content: NotRequired[str]
    listids: NotRequired[str]
    userid: NotRequired[str]
    links: NotRequired[list[Any]]
    id: NotRequired[str]
