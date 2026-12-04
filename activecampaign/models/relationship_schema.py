from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .labels_variant_jltayb import LabelsVariantJltayb, LabelsVariantJltaybDict


class RelationshipSchema(SdkBaseModel):
    id: Optional[str] = UNSET
    labels: Optional[LabelsVariantJltayb] = UNSET
    description: Optional[str] = UNSET
    namespace: Optional[str] = UNSET
    has_many: Optional[bool] = Field(default=UNSET, alias="hasMany")


class RelationshipSchemaDict(TypedDict):
    id: NotRequired[str]
    labels: NotRequired[LabelsVariantJltaybDict]
    description: NotRequired[str]
    namespace: NotRequired[str]
    has_many: NotRequired[bool]
