from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldOptionBulkRequest(SdkBaseModel):
    field: int
    """ID of the custom field to add options to"""

    label: Optional[str] = UNSET
    """Name of the option"""

    value: str
    """Value of the option"""

    orderid: Optional[int] = UNSET
    """Order for displaying the custom field option"""

    isdefault: Optional[bool] = UNSET
    """Whether or not this option is the default value"""


class FieldOptionBulkRequestDict(TypedDict):
    field: int
    label: NotRequired[str]
    value: str
    orderid: NotRequired[int]
    isdefault: NotRequired[bool]
