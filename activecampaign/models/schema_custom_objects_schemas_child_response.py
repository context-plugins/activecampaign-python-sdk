from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_schema_custom_objects_schemas_child_response import (
    FieldSchemaCustomObjectsSchemasChildResponse,
    FieldSchemaCustomObjectsSchemasChildResponseDict,
)
from .icons import Icons, IconsDict
from .labels import Labels, LabelsDict
from .relationships_schema_custom_objects_schemas_child_response import (
    RelationshipsSchemaCustomObjectsSchemasChildResponse,
    RelationshipsSchemaCustomObjectsSchemasChildResponseDict,
)


class SchemaCustomObjectsSchemasChildResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    parent_id: Optional[str] = Field(default=UNSET, alias="parentId")
    slug: Optional[str] = UNSET
    app_id: Optional[str] = Field(default=UNSET, alias="appId")
    visibility: Optional[str] = UNSET
    labels: Optional[Labels] = UNSET
    description: Optional[str] = UNSET
    fields: Optional[list[FieldSchemaCustomObjectsSchemasChildResponse]] = UNSET
    relationships: Optional[list[RelationshipsSchemaCustomObjectsSchemasChildResponse]] = UNSET
    icons: Optional[Icons] = UNSET


class SchemaCustomObjectsSchemasChildResponseDict(TypedDict):
    id: NotRequired[str]
    parent_id: NotRequired[str]
    slug: NotRequired[str]
    app_id: NotRequired[str]
    visibility: NotRequired[str]
    labels: NotRequired[LabelsDict]
    description: NotRequired[str]
    fields: NotRequired[list[FieldSchemaCustomObjectsSchemasChildResponseDict]]
    relationships: NotRequired[list[RelationshipsSchemaCustomObjectsSchemasChildResponseDict]]
    icons: NotRequired[IconsDict]
