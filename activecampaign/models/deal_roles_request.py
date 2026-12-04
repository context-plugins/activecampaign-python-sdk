from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealRolesRequest(SdkBaseModel):
    title: Optional[str] = UNSET
    """Title for the new deal role"""


class DealRolesRequestDict(TypedDict):
    title: NotRequired[str]
