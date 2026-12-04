from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_group_definition import LinksGroupDefinition, LinksGroupDefinitionDict


class GroupDefinition(SdkBaseModel):
    id: int = 0
    type_id: int = 0
    label: Optional[str] = UNSET
    ordernum: int = 0
    links: Optional[LinksGroupDefinition] = UNSET


class GroupDefinitionDict(TypedDict):
    id: NotRequired[int]
    type_id: NotRequired[int]
    label: NotRequired[str]
    ordernum: NotRequired[int]
    links: NotRequired[LinksGroupDefinitionDict]
