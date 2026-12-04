from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListGroups403ErrorCreateAListGroupPermission(SdkBaseModel):
    message: Optional[str] = UNSET


class ListGroups403ErrorCreateAListGroupPermissionDict(TypedDict):
    message: NotRequired[str]
