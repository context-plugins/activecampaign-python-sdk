from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_schema_custom_objects_schemas_public_response import (
    FieldSchemaCustomObjectsSchemasPublicResponse,
    FieldSchemaCustomObjectsSchemasPublicResponseDict,
)
from .icons import Icons, IconsDict
from .labels import Labels, LabelsDict
from .relationships_with_inherited import RelationshipsWithInherited, RelationshipsWithInheritedDict


class SchemaCustomObjectsSchemasPublicResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    slug: Optional[str] = UNSET
    visibility: Optional[str] = UNSET
    labels: Optional[Labels] = UNSET
    description: Optional[str] = UNSET
    app_id: Optional[str] = Field(default=UNSET, alias="appId")
    fields: Optional[list[FieldSchemaCustomObjectsSchemasPublicResponse]] = UNSET
    relationships: Optional[list[RelationshipsWithInherited]] = UNSET
    icons: Optional[Icons] = UNSET


class SchemaCustomObjectsSchemasPublicResponseDict(TypedDict):
    id: NotRequired[str]
    slug: NotRequired[str]
    visibility: NotRequired[str]
    labels: NotRequired[LabelsDict]
    description: NotRequired[str]
    app_id: NotRequired[str]
    fields: NotRequired[list[FieldSchemaCustomObjectsSchemasPublicResponseDict]]
    relationships: NotRequired[list[RelationshipsWithInheritedDict]]
    icons: NotRequired[IconsDict]
