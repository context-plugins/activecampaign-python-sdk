from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_accounts_request import AccountAccountsRequest, AccountAccountsRequestDict


class AccountsRequestUpdateAnAccountNew(SdkBaseModel):
    account: Optional[AccountAccountsRequest] = UNSET


class AccountsRequestUpdateAnAccountNewDict(TypedDict):
    account: NotRequired[AccountAccountsRequestDict]
