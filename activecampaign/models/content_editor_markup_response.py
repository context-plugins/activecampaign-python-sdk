from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContentEditorMarkupResponse(SdkBaseModel):
    html: Optional[str] = UNSET
    css: Optional[str] = UNSET


class ContentEditorMarkupResponseDict(TypedDict):
    html: NotRequired[str]
    css: NotRequired[str]
