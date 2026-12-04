from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccounts(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    reassign: Optional[bool] = UNSET
    assign_to_all_accounts: bool


class AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsDict(TypedDict):
    reassign: NotRequired[bool]
    assign_to_all_accounts: bool
