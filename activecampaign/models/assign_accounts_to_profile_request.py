from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssignAccountsToProfileRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    account_ids: list[int]
    reassign: Optional[bool] = UNSET


class AssignAccountsToProfileRequestDict(TypedDict):
    account_ids: list[int]
    reassign: NotRequired[bool]
