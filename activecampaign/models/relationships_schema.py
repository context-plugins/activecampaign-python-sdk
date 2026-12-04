from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .labels import Labels, LabelsDict


class RelationshipsSchema(SdkBaseModel):
    id: Optional[str] = UNSET
    labels: Optional[Labels] = UNSET
    description: Optional[str] = UNSET
    namespace: Optional[str] = UNSET
    has_many: bool = Field(default=True, alias="hasMany")


class RelationshipsSchemaDict(TypedDict):
    id: NotRequired[str]
    labels: NotRequired[LabelsDict]
    description: NotRequired[str]
    namespace: NotRequired[str]
    has_many: NotRequired[bool]
