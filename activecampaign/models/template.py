from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Template(SdkBaseModel):
    userid: Optional[str] = UNSET
    ed_instanceid: Optional[str] = UNSET
    ed_version: Optional[str] = UNSET
    name: Optional[str] = UNSET
    subject: Optional[Any] = UNSET
    content: Optional[str] = UNSET
    categoryid: Optional[str] = UNSET
    used: Optional[str] = UNSET
    waitpreview: Optional[str] = UNSET
    importnum: Optional[str] = UNSET
    mdate: Optional[str] = UNSET
    preview_content: Optional[Any] = UNSET
    modified: Optional[str] = UNSET
    hidden: Optional[str] = UNSET
    links: Optional[list[Any]] = UNSET
    id: Optional[str] = UNSET


class TemplateDict(TypedDict):
    userid: NotRequired[str]
    ed_instanceid: NotRequired[str]
    ed_version: NotRequired[str]
    name: NotRequired[str]
    subject: NotRequired[Any]
    content: NotRequired[str]
    categoryid: NotRequired[str]
    used: NotRequired[str]
    waitpreview: NotRequired[str]
    importnum: NotRequired[str]
    mdate: NotRequired[str]
    preview_content: NotRequired[Any]
    modified: NotRequired[str]
    hidden: NotRequired[str]
    links: NotRequired[list[Any]]
    id: NotRequired[str]
