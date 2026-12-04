from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .unions.assigned_accounts import AssignedAccounts, AssignedAccountsDict


class ProfileResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int
    reseller_id: int
    name: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    assigned_accounts_count: int
    assigned_accounts: Optional[AssignedAccounts] = UNSET


class ProfileResponseDict(TypedDict):
    id: int
    reseller_id: int
    name: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    assigned_accounts_count: int
    assigned_accounts: NotRequired[AssignedAccountsDict]
