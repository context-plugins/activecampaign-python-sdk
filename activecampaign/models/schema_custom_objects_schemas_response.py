from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_schema import FieldSchema, FieldSchemaDict
from .icons import Icons, IconsDict
from .labels import Labels, LabelsDict
from .relationships_schema import RelationshipsSchema, RelationshipsSchemaDict


class SchemaCustomObjectsSchemasResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    slug: Optional[str] = UNSET
    labels: Optional[Labels] = UNSET
    description: Optional[str] = UNSET
    app_id: Optional[str] = Field(default=UNSET, alias="appId")
    fields: Optional[list[FieldSchema]] = UNSET
    icons: Optional[Icons] = UNSET
    relationships: Optional[list[RelationshipsSchema]] = UNSET
    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    updated_timestamp: Optional[str] = Field(default=UNSET, alias="updatedTimestamp")


class SchemaCustomObjectsSchemasResponseDict(TypedDict):
    id: NotRequired[str]
    slug: NotRequired[str]
    labels: NotRequired[LabelsDict]
    description: NotRequired[str]
    app_id: NotRequired[str]
    fields: NotRequired[list[FieldSchemaDict]]
    icons: NotRequired[IconsDict]
    relationships: NotRequired[list[RelationshipsSchemaDict]]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
