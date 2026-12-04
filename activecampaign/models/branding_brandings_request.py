from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BrandingBrandingsRequest(SdkBaseModel):
    groupid: int = 3
    """The group ID. This value will always be 3."""

    site_name: Optional[str] = Field(default=UNSET, alias="siteName")
    """Title of software. Example: 'ActiveCampaign Email Marketing'"""

    site_logo: Optional[str] = Field(default=UNSET, alias="siteLogo")
    site_logo_small: Optional[str] = Field(default=UNSET, alias="siteLogoSmall")
    """URL of small logo. Small logos appear in the header of the admin panel."""

    header_text_value: Optional[str] = Field(default=UNSET, alias="headerTextValue")
    """Content of non-removable header. Example: text header content"""

    header_html_value: Optional[str] = Field(default=UNSET, alias="headerHtmlValue")
    """Content of non-removable header. Example: <p>header content here</p>"""

    footer_text_value: Optional[str] = Field(default=UNSET, alias="footerTextValue")
    """Content of non-removeable footer. Example: text footer content"""

    footer_html_value: Optional[str] = Field(default=UNSET, alias="footerHtmlValue")
    """Content of non-removeable footer. Example: <p>footer content here</p>"""

    copyright: Optional[bool] = UNSET
    """unknown"""

    version: Optional[bool] = UNSET
    """unknown"""

    license: Optional[bool] = UNSET
    """unknown"""

    links: Optional[bool] = UNSET
    """External links. To enable (which is the default) exclude this parameter entirely. To disable (remove our
    branding), just pass this parameter with any value."""

    help: Optional[str] = UNSET
    admin_template_htm: Optional[str] = Field(default=UNSET, alias="adminTemplateHtm")
    """The actual HTML template (ONLY AVAILABLE FOR CERTAIN PLANS)"""

    admin_template_css: Optional[str] = Field(default=UNSET, alias="adminTemplateCss")
    """The actual CSS. Example: test color: green; (ONLY AVAILABLE FOR CERTAIN PLANS)"""

    public_template_htm: Optional[str] = Field(default=UNSET, alias="publicTemplateHtm")
    """The actual HTML template (ONLY AVAILABLE FOR CERTAIN PLANS)"""

    public_template_css: Optional[str] = Field(default=UNSET, alias="publicTemplateCss")
    """The actual CSS. Example: test color: green; (ONLY AVAILABLE FOR CERTAIN PLANS)"""

    favicon: Optional[str] = UNSET
    """URL of the favicon."""


class BrandingBrandingsRequestDict(TypedDict):
    groupid: NotRequired[int]
    site_name: NotRequired[str]
    site_logo: NotRequired[str]
    site_logo_small: NotRequired[str]
    header_text_value: NotRequired[str]
    header_html_value: NotRequired[str]
    footer_text_value: NotRequired[str]
    footer_html_value: NotRequired[str]
    copyright: NotRequired[bool]
    version: NotRequired[bool]
    license: NotRequired[bool]
    links: NotRequired[bool]
    help: NotRequired[str]
    admin_template_htm: NotRequired[str]
    admin_template_css: NotRequired[str]
    public_template_htm: NotRequired[str]
    public_template_css: NotRequired[str]
    favicon: NotRequired[str]
