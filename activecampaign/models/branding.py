from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Branding(SdkBaseModel):
    groupid: Optional[str] = UNSET
    site_name: Optional[str] = Field(default=UNSET, alias="siteName")
    site_logo: Optional[str] = Field(default=UNSET, alias="siteLogo")
    site_logo_small: Optional[str] = Field(default=UNSET, alias="siteLogoSmall")
    header_text_value: Optional[str] = Field(default=UNSET, alias="headerTextValue")
    header_html_value: Optional[str] = Field(default=UNSET, alias="headerHtmlValue")
    footer_text_value: Optional[str] = Field(default=UNSET, alias="footerTextValue")
    footer_html_value: Optional[str] = Field(default=UNSET, alias="footerHtmlValue")
    copyright: Optional[str] = UNSET
    version: Optional[str] = UNSET
    license: Optional[str] = UNSET
    links: Optional[str] = UNSET
    help: Optional[str] = UNSET
    admin_template_htm: Optional[str] = Field(default=UNSET, alias="adminTemplateHtm")
    admin_template_css: Optional[str] = Field(default=UNSET, alias="adminTemplateCss")
    public_template_htm: Optional[str] = Field(default=UNSET, alias="publicTemplateHtm")
    public_template_css: Optional[str] = Field(default=UNSET, alias="publicTemplateCss")
    favicon: Optional[Any] = UNSET
    id: Optional[str] = UNSET


class BrandingDict(TypedDict):
    groupid: NotRequired[str]
    site_name: NotRequired[str]
    site_logo: NotRequired[str]
    site_logo_small: NotRequired[str]
    header_text_value: NotRequired[str]
    header_html_value: NotRequired[str]
    footer_text_value: NotRequired[str]
    footer_html_value: NotRequired[str]
    copyright: NotRequired[str]
    version: NotRequired[str]
    license: NotRequired[str]
    links: NotRequired[str]
    help: NotRequired[str]
    admin_template_htm: NotRequired[str]
    admin_template_css: NotRequired[str]
    public_template_htm: NotRequired[str]
    public_template_css: NotRequired[str]
    favicon: NotRequired[Any]
    id: NotRequired[str]
