from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_fields_api import (
    LinksActiveCampaignApiV3FieldsApi,
    LinksActiveCampaignApiV3FieldsApiDict,
)


class FieldFieldsResponse(SdkBaseModel):
    title: Optional[str] = UNSET
    descript: Optional[Any] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    isrequired: Optional[str] = UNSET
    perstag: Optional[str] = UNSET
    defval: Optional[Any] = UNSET
    show_in_list: Optional[str] = UNSET
    rows: Optional[str] = UNSET
    cols: Optional[str] = UNSET
    visible: Optional[str] = UNSET
    service: Optional[str] = UNSET
    ordernum: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    options: Optional[list[Any]] = UNSET
    relations: Optional[list[Any]] = UNSET
    links: Optional[LinksActiveCampaignApiV3FieldsApi] = UNSET
    id: Optional[str] = UNSET


class FieldFieldsResponseDict(TypedDict):
    title: NotRequired[str]
    descript: NotRequired[Any]
    type_: NotRequired[str]
    isrequired: NotRequired[str]
    perstag: NotRequired[str]
    defval: NotRequired[Any]
    show_in_list: NotRequired[str]
    rows: NotRequired[str]
    cols: NotRequired[str]
    visible: NotRequired[str]
    service: NotRequired[str]
    ordernum: NotRequired[str]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    options: NotRequired[list[Any]]
    relations: NotRequired[list[Any]]
    links: NotRequired[LinksActiveCampaignApiV3FieldsApiDict]
    id: NotRequired[str]
