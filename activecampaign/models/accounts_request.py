from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account import Account, AccountDict


class AccountsRequest(SdkBaseModel):
    account: Optional[Account] = UNSET


class AccountsRequestDict(TypedDict):
    account: NotRequired[AccountDict]
