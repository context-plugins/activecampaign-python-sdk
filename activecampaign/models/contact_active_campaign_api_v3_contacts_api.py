from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactActiveCampaignApiV3ContactsApi(SdkBaseModel):
    email: Optional[str] = UNSET
    """Email address of the new contact. Example: 'test@example.com'. This field is required unless a phone number is
    provided and the account has opted-in to phone only contacts."""

    allow_null_email: Optional[bool] = Field(default=UNSET, alias="allowNullEmail")
    """Option to allow phone-only contacts."""

    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    """First name of the new contact."""

    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    """Last name of the new contact."""

    phone: Optional[str] = UNSET
    """Phone number of the contact."""

    field_values: Optional[list[Any]] = Field(default=UNSET, alias="fieldValues")
    """Contact's custom field values [{field id, value}]"""

    orgid: Optional[int] = UNSET
    """(Deprecated) Please use Account-Contact end points"""


class ContactActiveCampaignApiV3ContactsApiDict(TypedDict):
    email: NotRequired[str]
    allow_null_email: NotRequired[bool]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    phone: NotRequired[str]
    field_values: NotRequired[list[Any]]
    orgid: NotRequired[int]
