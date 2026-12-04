from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IconsSchema(SdkBaseModel):
    default: Optional[str] = UNSET
    """URI location of the default icon shown on Schema"""


class IconsSchemaDict(TypedDict):
    default: NotRequired[str]
