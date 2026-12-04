from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Templates404ErrorRetrieveATemplate(SdkBaseModel):
    message: Optional[str] = UNSET


class Templates404ErrorRetrieveATemplateDict(TypedDict):
    message: NotRequired[str]
