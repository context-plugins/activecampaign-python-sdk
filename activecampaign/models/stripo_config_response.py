from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .all_messages_arr import AllMessagesArr, AllMessagesArrDict
from .color_picker_brand_kit import ColorPickerBrandKit, ColorPickerBrandKitDict


class StripoConfigResponse(SdkBaseModel):
    stripo_script_src: Optional[str] = Field(default=UNSET, alias="stripoScriptSrc")
    stripo_api_base_url: Optional[str] = Field(default=UNSET, alias="stripoApiBaseUrl")
    locale_code: Optional[str] = Field(default=UNSET, alias="localeCode")
    allowed_script_source_domains: Optional[list[str]] = Field(default=UNSET, alias="allowedScriptSourceDomains")
    content_api_url: Optional[str] = Field(default=UNSET, alias="contentApiUrl")
    hosted_mounter_js_url: Optional[str] = Field(default=UNSET, alias="hostedMounterJsUrl")
    color_picker_brand_kits: Optional[list[ColorPickerBrandKit]] = Field(default=UNSET, alias="colorPickerBrandKits")
    branding_footer_html_content: Optional[str] = Field(default=UNSET, alias="brandingFooterHtmlContent")
    all_messages_arr: Optional[list[AllMessagesArr]] = Field(default=UNSET, alias="allMessagesArr")


class StripoConfigResponseDict(TypedDict):
    stripo_script_src: NotRequired[str]
    stripo_api_base_url: NotRequired[str]
    locale_code: NotRequired[str]
    allowed_script_source_domains: NotRequired[list[str]]
    content_api_url: NotRequired[str]
    hosted_mounter_js_url: NotRequired[str]
    color_picker_brand_kits: NotRequired[list[ColorPickerBrandKitDict]]
    branding_footer_html_content: NotRequired[str]
    all_messages_arr: NotRequired[list[AllMessagesArrDict]]
