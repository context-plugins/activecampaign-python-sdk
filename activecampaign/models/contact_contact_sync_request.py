from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactContactSyncRequest(SdkBaseModel):
    email: str
    """Email address of the contact to sync"""

    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    phone: Optional[str] = UNSET
    field_values: Optional[list[Any]] = Field(default=UNSET, alias="fieldValues")
    """Contact's custom field values [{field, value}]"""

    orgid: Optional[int] = UNSET
    """(Deprecated) Please use Account-Contact end points"""

    deleted: Optional[bool] = UNSET
    """(Deprecated) Please use the DELETE endpoint"""


class ContactContactSyncRequestDict(TypedDict):
    email: str
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    phone: NotRequired[str]
    field_values: NotRequired[list[Any]]
    orgid: NotRequired[int]
    deleted: NotRequired[bool]
