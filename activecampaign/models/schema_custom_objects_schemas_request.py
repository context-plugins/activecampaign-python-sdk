from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_with_slug import FieldWithSlug, FieldWithSlugDict
from .labels_schema import LabelsSchema, LabelsSchemaDict
from .relationship_schema import RelationshipSchema, RelationshipSchemaDict


class SchemaCustomObjectsSchemasRequest(SdkBaseModel):
    slug: Optional[str] = UNSET
    labels: Optional[LabelsSchema] = UNSET
    description: Optional[str] = UNSET
    """Description of the Schema"""

    fields: Optional[list[FieldWithSlug]] = UNSET
    """List of Schema fields"""

    relationships: Optional[list[RelationshipSchema]] = UNSET


class SchemaCustomObjectsSchemasRequestDict(TypedDict):
    slug: NotRequired[str]
    labels: NotRequired[LabelsSchemaDict]
    description: NotRequired[str]
    fields: NotRequired[list[FieldWithSlugDict]]
    relationships: NotRequired[list[RelationshipSchemaDict]]
