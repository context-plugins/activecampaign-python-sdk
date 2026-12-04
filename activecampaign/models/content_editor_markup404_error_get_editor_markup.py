from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContentEditorMarkup404ErrorGetEditorMarkup(SdkBaseModel):
    message: Optional[str] = UNSET


class ContentEditorMarkup404ErrorGetEditorMarkupDict(TypedDict):
    message: NotRequired[str]
