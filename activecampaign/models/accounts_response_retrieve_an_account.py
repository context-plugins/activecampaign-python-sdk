from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_accounts_response_retrieve_an_account import (
    AccountAccountsResponseRetrieveAnAccount,
    AccountAccountsResponseRetrieveAnAccountDict,
)


class AccountsResponseRetrieveAnAccount(SdkBaseModel):
    account: Optional[AccountAccountsResponseRetrieveAnAccount] = UNSET


class AccountsResponseRetrieveAnAccountDict(TypedDict):
    account: NotRequired[AccountAccountsResponseRetrieveAnAccountDict]
