from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PersonalizationPersonalizationsResponseEditVariable(SdkBaseModel):
    userid: Optional[str] = UNSET
    tag: Optional[str] = UNSET
    name: Optional[str] = UNSET
    content: Optional[str] = UNSET
    format: Optional[str] = UNSET
    created_timestamp: Optional[str] = UNSET
    updated_timestamp: Optional[str] = UNSET
    created_by: Optional[Any] = UNSET
    updated_by: Optional[Any] = UNSET
    listids: Optional[str] = UNSET
    links: Optional[list[Any]] = UNSET
    id: Optional[str] = UNSET


class PersonalizationPersonalizationsResponseEditVariableDict(TypedDict):
    userid: NotRequired[str]
    tag: NotRequired[str]
    name: NotRequired[str]
    content: NotRequired[str]
    format: NotRequired[str]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    created_by: NotRequired[Any]
    updated_by: NotRequired[Any]
    listids: NotRequired[str]
    links: NotRequired[list[Any]]
    id: NotRequired[str]
