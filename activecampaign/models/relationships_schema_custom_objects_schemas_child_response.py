from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .labels import Labels, LabelsDict


class RelationshipsSchemaCustomObjectsSchemasChildResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    labels: Optional[Labels] = UNSET
    description: Optional[str] = UNSET
    namespace: Optional[str] = UNSET
    inherited: bool = True


class RelationshipsSchemaCustomObjectsSchemasChildResponseDict(TypedDict):
    id: NotRequired[str]
    labels: NotRequired[LabelsDict]
    description: NotRequired[str]
    namespace: NotRequired[str]
    inherited: NotRequired[bool]
