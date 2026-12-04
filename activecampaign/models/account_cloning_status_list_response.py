from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .account_cloning_status_list_pagination import (
    AccountCloningStatusListPagination,
    AccountCloningStatusListPaginationDict,
)
from .account_cloning_status_response import AccountCloningStatusResponse, AccountCloningStatusResponseDict


class AccountCloningStatusListResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    items: list[AccountCloningStatusResponse]
    pagination: AccountCloningStatusListPagination


class AccountCloningStatusListResponseDict(TypedDict):
    items: list[AccountCloningStatusResponseDict]
    pagination: AccountCloningStatusListPaginationDict
