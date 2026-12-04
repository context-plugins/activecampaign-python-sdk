from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..child_account_response import ChildAccountResponse, ChildAccountResponseDict

HostedAccounts: TypeAlias = Annotated[
    list[ChildAccountResponse] | dict[str, ChildAccountResponse] | Unknown, Field(union_mode="left_to_right")
]

HostedAccountsDict: TypeAlias = list[ChildAccountResponseDict] | dict[str, ChildAccountResponseDict]
