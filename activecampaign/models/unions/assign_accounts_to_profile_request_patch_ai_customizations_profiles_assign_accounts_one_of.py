from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..assign_accounts_to_profile_request import AssignAccountsToProfileRequest, AssignAccountsToProfileRequestDict
from ..assign_accounts_to_profile_request_patch_ai_customizations_profiles_assign_accounts import (
    AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccounts,
    AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsDict,
)

AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOf: TypeAlias = Annotated[
    (
        AssignAccountsToProfileRequest
        | AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccounts
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]
"""You cannot provide non-empty accountIds and set assignToAllAccounts to true at the same time."""

AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOfDict: TypeAlias = (
    AssignAccountsToProfileRequestDict | AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsDict
)
