from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactContactsRequest(SdkBaseModel):
    email: Optional[str] = UNSET
    """Contact's email address"""

    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    """Contact's first name"""

    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    """Contact's last name"""

    phone: Optional[str] = UNSET
    """Contact's phone number"""

    field_values: Optional[list[Any]] = Field(default=UNSET, alias="fieldValues")
    """Contact's custom field values [{field, value}]"""

    deleted: Optional[bool] = UNSET
    """(Deprecated) Please use the the Delete endpoint"""

    orgid: Optional[int] = UNSET
    """(Deprecated) Please use Account-Contact end points"""


class ContactContactsRequestDict(TypedDict):
    email: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    phone: NotRequired[str]
    field_values: NotRequired[list[Any]]
    deleted: NotRequired[bool]
    orgid: NotRequired[int]
