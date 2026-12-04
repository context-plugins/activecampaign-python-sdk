from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_account import FieldAccount, FieldAccountDict


class AccountAccountsResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    account_url: Optional[str] = Field(default=UNSET, alias="accountUrl")
    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    updated_timestamp: Optional[str] = Field(default=UNSET, alias="updatedTimestamp")
    links: Optional[list[Any]] = UNSET
    fields: Optional[list[FieldAccount]] = UNSET
    id: Optional[str] = UNSET


class AccountAccountsResponseDict(TypedDict):
    name: NotRequired[str]
    account_url: NotRequired[str]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    links: NotRequired[list[Any]]
    fields: NotRequired[list[FieldAccountDict]]
    id: NotRequired[str]
