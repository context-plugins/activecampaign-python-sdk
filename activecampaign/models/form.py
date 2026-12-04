from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .actiondata import Actiondata, ActiondataDict
from .cfield import Cfield, CfieldDict
from .links_active_campaign_api_v3_forms_api import (
    LinksActiveCampaignApiV3FormsApi,
    LinksActiveCampaignApiV3FormsApiDict,
)
from .options import Options, OptionsDict
from .style import Style, StyleDict
from .submitdata import Submitdata, SubmitdataDict


class Form(SdkBaseModel):
    name: Optional[str] = UNSET
    action: Optional[str] = UNSET
    actiondata: Optional[Actiondata] = UNSET
    submit: Optional[str] = UNSET
    submitdata: Optional[Submitdata] = UNSET
    url: Optional[str] = UNSET
    layout: Optional[str] = UNSET
    title: Optional[str] = UNSET
    body: Optional[str] = UNSET
    button: Optional[str] = UNSET
    thanks: Optional[str] = UNSET
    style: Optional[Style] = UNSET
    options: Optional[Options] = UNSET
    cfields: Optional[list[Cfield]] = UNSET
    parentformid: Optional[str] = UNSET
    userid: Optional[str] = UNSET
    addressid: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    entries: Optional[str] = UNSET
    aid: Optional[Any] = UNSET
    links: Optional[LinksActiveCampaignApiV3FormsApi] = UNSET
    id: Optional[str] = UNSET
    address: Optional[Any] = UNSET


class FormDict(TypedDict):
    name: NotRequired[str]
    action: NotRequired[str]
    actiondata: NotRequired[ActiondataDict]
    submit: NotRequired[str]
    submitdata: NotRequired[SubmitdataDict]
    url: NotRequired[str]
    layout: NotRequired[str]
    title: NotRequired[str]
    body: NotRequired[str]
    button: NotRequired[str]
    thanks: NotRequired[str]
    style: NotRequired[StyleDict]
    options: NotRequired[OptionsDict]
    cfields: NotRequired[list[CfieldDict]]
    parentformid: NotRequired[str]
    userid: NotRequired[str]
    addressid: NotRequired[str]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    entries: NotRequired[str]
    aid: NotRequired[Any]
    links: NotRequired[LinksActiveCampaignApiV3FormsApiDict]
    id: NotRequired[str]
    address: NotRequired[Any]
