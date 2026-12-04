from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class ChildAccountResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int
    reseller_id: OptionalNullable[int] = UNSET
    account_name: OptionalNullable[str] = UNSET
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime


class ChildAccountResponseDict(TypedDict):
    id: int
    reseller_id: NotRequired[int | None]
    account_name: NotRequired[str | None]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
