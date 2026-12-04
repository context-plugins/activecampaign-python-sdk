from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_fields_api import (
    LinksActiveCampaignApiV3FieldsApi,
    LinksActiveCampaignApiV3FieldsApiDict,
)


class FieldFieldsResponseUpdateAField(SdkBaseModel):
    title: Optional[str] = UNSET
    descript: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    isrequired: int = 0
    perstag: Optional[str] = UNSET
    defval: Optional[str] = UNSET
    show_in_list: int = 0
    rows: int = 0
    cols: int = 0
    visible: int = 0
    service: Optional[str] = UNSET
    ordernum: int = 0
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3FieldsApi] = UNSET
    id: Optional[str] = UNSET


class FieldFieldsResponseUpdateAFieldDict(TypedDict):
    title: NotRequired[str]
    descript: NotRequired[str]
    type_: NotRequired[str]
    isrequired: NotRequired[int]
    perstag: NotRequired[str]
    defval: NotRequired[str]
    show_in_list: NotRequired[int]
    rows: NotRequired[int]
    cols: NotRequired[int]
    visible: NotRequired[int]
    service: NotRequired[str]
    ordernum: NotRequired[int]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3FieldsApiDict]
    id: NotRequired[str]
