from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_with_slug import FieldWithSlug, FieldWithSlugDict
from .labels_variant_jltayb import LabelsVariantJltayb, LabelsVariantJltaybDict
from .relationships import Relationships, RelationshipsDict


class SchemaCustomObjectsSchemasPublicRequest(SdkBaseModel):
    slug: Optional[str] = UNSET
    app_id: Optional[str] = Field(default=UNSET, alias="appId")
    labels: Optional[LabelsVariantJltayb] = UNSET
    description: Optional[str] = UNSET
    fields: Optional[list[FieldWithSlug]] = UNSET
    relationships: Optional[list[Relationships]] = UNSET


class SchemaCustomObjectsSchemasPublicRequestDict(TypedDict):
    slug: NotRequired[str]
    app_id: NotRequired[str]
    labels: NotRequired[LabelsVariantJltaybDict]
    description: NotRequired[str]
    fields: NotRequired[list[FieldWithSlugDict]]
    relationships: NotRequired[list[RelationshipsDict]]
