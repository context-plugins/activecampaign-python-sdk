from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Icons(SdkBaseModel):
    default: Optional[str] = UNSET


class IconsDict(TypedDict):
    default: NotRequired[str]
