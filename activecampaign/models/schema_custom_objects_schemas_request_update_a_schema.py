from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_with_value import FieldWithValue, FieldWithValueDict
from .icons_schema import IconsSchema, IconsSchemaDict
from .labels_schema import LabelsSchema, LabelsSchemaDict
from .relationships import Relationships, RelationshipsDict


class SchemaCustomObjectsSchemasRequestUpdateASchema(SdkBaseModel):
    slug: Optional[str] = UNSET
    labels: Optional[LabelsSchema] = UNSET
    description: Optional[str] = UNSET
    """Text description of the Schema"""

    app_id: Optional[str] = Field(default=UNSET, alias="appId")
    fields: Optional[list[FieldWithValue]] = UNSET
    icons: Optional[IconsSchema] = UNSET
    relationships: Optional[Relationships] = UNSET


class SchemaCustomObjectsSchemasRequestUpdateASchemaDict(TypedDict):
    slug: NotRequired[str]
    labels: NotRequired[LabelsSchemaDict]
    description: NotRequired[str]
    app_id: NotRequired[str]
    fields: NotRequired[list[FieldWithValueDict]]
    icons: NotRequired[IconsSchemaDict]
    relationships: NotRequired[RelationshipsDict]
