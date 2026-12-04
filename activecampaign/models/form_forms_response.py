from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .actiondata_form import ActiondataForm, ActiondataFormDict
from .cfield_form import CfieldForm, CfieldFormDict
from .links_active_campaign_api_v3_forms_api import (
    LinksActiveCampaignApiV3FormsApi,
    LinksActiveCampaignApiV3FormsApiDict,
)
from .options_form import OptionsForm, OptionsFormDict
from .style_form import StyleForm, StyleFormDict
from .submitdata import Submitdata, SubmitdataDict


class FormFormsResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    action: Optional[str] = UNSET
    actiondata: Optional[ActiondataForm] = UNSET
    submit: Optional[str] = UNSET
    submitdata: Optional[Submitdata] = UNSET
    url: Optional[str] = UNSET
    layout: Optional[str] = UNSET
    title: Optional[str] = UNSET
    body: Optional[str] = UNSET
    button: Optional[str] = UNSET
    thanks: Optional[str] = UNSET
    style: Optional[StyleForm] = UNSET
    options: Optional[OptionsForm] = UNSET
    cfields: Optional[list[CfieldForm]] = UNSET
    parentformid: Optional[str] = UNSET
    userid: Optional[str] = UNSET
    addressid: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    entries: Optional[str] = UNSET
    aid: Optional[str] = UNSET
    defaultscreenshot: Optional[str] = UNSET
    recent: Optional[list[Any]] = UNSET
    contacts: int = 0
    deals: int = 0
    links: Optional[LinksActiveCampaignApiV3FormsApi] = UNSET
    id: Optional[str] = UNSET
    address: Optional[Any] = UNSET


class FormFormsResponseDict(TypedDict):
    name: NotRequired[str]
    action: NotRequired[str]
    actiondata: NotRequired[ActiondataFormDict]
    submit: NotRequired[str]
    submitdata: NotRequired[SubmitdataDict]
    url: NotRequired[str]
    layout: NotRequired[str]
    title: NotRequired[str]
    body: NotRequired[str]
    button: NotRequired[str]
    thanks: NotRequired[str]
    style: NotRequired[StyleFormDict]
    options: NotRequired[OptionsFormDict]
    cfields: NotRequired[list[CfieldFormDict]]
    parentformid: NotRequired[str]
    userid: NotRequired[str]
    addressid: NotRequired[str]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    entries: NotRequired[str]
    aid: NotRequired[str]
    defaultscreenshot: NotRequired[str]
    recent: NotRequired[list[Any]]
    contacts: NotRequired[int]
    deals: NotRequired[int]
    links: NotRequired[LinksActiveCampaignApiV3FormsApiDict]
    id: NotRequired[str]
    address: NotRequired[Any]
