from __future__ import annotations

from typing import Any

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class ContactReadSimple(SdkBaseModel):
    first_name: OptionalNullable[str] = UNSET
    last_name: OptionalNullable[str] = UNSET
    email: OptionalNullable[EmailStr] = UNSET
    meta: Optional[Any] = UNSET
    canonical_phone: OptionalNullable[str] = UNSET
    is_deleted: Optional[bool] = UNSET
    phone: str
    id: str
    created_on: Optional[RFC3339DateTime] = UNSET
    last_updated_on: RFC3339DateTime
    source: str
    external_url: OptionalNullable[str] = UNSET


class ContactReadSimpleDict(TypedDict):
    first_name: NotRequired[str | None]
    last_name: NotRequired[str | None]
    email: NotRequired[EmailStr | None]
    meta: NotRequired[Any]
    canonical_phone: NotRequired[str | None]
    is_deleted: NotRequired[bool]
    phone: str
    id: str
    created_on: NotRequired[RFC3339DateTime]
    last_updated_on: RFC3339DateTime
    source: str
    external_url: NotRequired[str | None]
