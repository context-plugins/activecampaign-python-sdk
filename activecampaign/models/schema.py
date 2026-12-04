from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_active_campaign_api_v3_custom_objects_api import (
    FieldActiveCampaignApiV3CustomObjectsApi,
    FieldActiveCampaignApiV3CustomObjectsApiDict,
)
from .icons import Icons, IconsDict
from .labels import Labels, LabelsDict
from .relationship import Relationship, RelationshipDict


class Schema(SdkBaseModel):
    id: Optional[str] = UNSET
    slug: Optional[str] = UNSET
    visibility: Optional[str] = UNSET
    labels: Optional[Labels] = UNSET
    description: Optional[str] = UNSET
    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    updated_timestamp: Optional[str] = Field(default=UNSET, alias="updatedTimestamp")
    fields: Optional[list[FieldActiveCampaignApiV3CustomObjectsApi]] = UNSET
    icons: Optional[Icons] = UNSET
    relationships: Optional[list[Relationship]] = UNSET


class SchemaDict(TypedDict):
    id: NotRequired[str]
    slug: NotRequired[str]
    visibility: NotRequired[str]
    labels: NotRequired[LabelsDict]
    description: NotRequired[str]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    fields: NotRequired[list[FieldActiveCampaignApiV3CustomObjectsApiDict]]
    icons: NotRequired[IconsDict]
    relationships: NotRequired[list[RelationshipDict]]
