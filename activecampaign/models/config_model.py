from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_config import LinksConfig, LinksConfigDict


class ConfigModel(SdkBaseModel):
    keyname: Optional[str] = UNSET
    section: Optional[str] = UNSET
    item: Optional[str] = UNSET
    userid: Optional[str] = UNSET
    val: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    links: Optional[LinksConfig] = UNSET
    id: Optional[str] = UNSET
    owner: Optional[str] = UNSET


class ConfigModelDict(TypedDict):
    keyname: NotRequired[str]
    section: NotRequired[str]
    item: NotRequired[str]
    userid: NotRequired[str]
    val: NotRequired[str]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    links: NotRequired[LinksConfigDict]
    id: NotRequired[str]
    owner: NotRequired[str]
