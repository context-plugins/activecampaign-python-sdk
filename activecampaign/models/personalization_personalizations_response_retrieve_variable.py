from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PersonalizationPersonalizationsResponseRetrieveVariable(SdkBaseModel):
    name: Optional[str] = UNSET
    tag: Optional[str] = UNSET
    format: Optional[str] = UNSET
    content: Optional[str] = UNSET
    list_ids: Optional[str] = Field(default=UNSET, alias="listIds")
    list_names: Optional[str] = Field(default=UNSET, alias="listNames")
    lists_count: Optional[str] = Field(default=UNSET, alias="listsCount")
    links: Optional[list[Any]] = UNSET
    id: Optional[str] = UNSET


class PersonalizationPersonalizationsResponseRetrieveVariableDict(TypedDict):
    name: NotRequired[str]
    tag: NotRequired[str]
    format: NotRequired[str]
    content: NotRequired[str]
    list_ids: NotRequired[str]
    list_names: NotRequired[str]
    lists_count: NotRequired[str]
    links: NotRequired[list[Any]]
    id: NotRequired[str]
