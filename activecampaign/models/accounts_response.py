from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_accounts_response import AccountAccountsResponse, AccountAccountsResponseDict


class AccountsResponse(SdkBaseModel):
    account: Optional[AccountAccountsResponse] = UNSET


class AccountsResponseDict(TypedDict):
    account: NotRequired[AccountAccountsResponseDict]
