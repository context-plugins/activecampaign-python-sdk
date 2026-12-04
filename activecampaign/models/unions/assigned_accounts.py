from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..child_account_data import ChildAccountData, ChildAccountDataDict

AssignedAccounts: TypeAlias = Annotated[
    list[ChildAccountData] | None | dict[str, ChildAccountData] | None | Unknown, Field(union_mode="left_to_right")
]

AssignedAccountsDict: TypeAlias = list[ChildAccountDataDict] | None | dict[str, ChildAccountDataDict] | None
