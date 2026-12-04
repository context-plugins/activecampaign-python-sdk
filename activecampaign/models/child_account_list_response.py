from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .child_accounts_pagination_metadata import ChildAccountsPaginationMetadata, ChildAccountsPaginationMetadataDict
from .unions.hosted_accounts import HostedAccounts, HostedAccountsDict


class ChildAccountListResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    hosted_accounts: HostedAccounts
    pagination: ChildAccountsPaginationMetadata


class ChildAccountListResponseDict(TypedDict):
    hosted_accounts: HostedAccountsDict
    pagination: ChildAccountsPaginationMetadataDict
