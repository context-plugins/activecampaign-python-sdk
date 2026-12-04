from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_with_inherited import FieldWithInherited, FieldWithInheritedDict
from .icons import Icons, IconsDict
from .labels import Labels, LabelsDict
from .relationships_with_inherited import RelationshipsWithInherited, RelationshipsWithInheritedDict


class SchemaCustomObjectsSchemasFieldsResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    slug: Optional[str] = UNSET
    visibility: Optional[str] = UNSET
    labels: Optional[Labels] = UNSET
    description: Optional[str] = UNSET
    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    updated_timestamp: Optional[str] = Field(default=UNSET, alias="updatedTimestamp")
    fields: Optional[list[FieldWithInherited]] = UNSET
    icons: Optional[Icons] = UNSET
    relationships: Optional[list[RelationshipsWithInherited]] = UNSET


class SchemaCustomObjectsSchemasFieldsResponseDict(TypedDict):
    id: NotRequired[str]
    slug: NotRequired[str]
    visibility: NotRequired[str]
    labels: NotRequired[LabelsDict]
    description: NotRequired[str]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    fields: NotRequired[list[FieldWithInheritedDict]]
    icons: NotRequired[IconsDict]
    relationships: NotRequired[list[RelationshipsWithInheritedDict]]
