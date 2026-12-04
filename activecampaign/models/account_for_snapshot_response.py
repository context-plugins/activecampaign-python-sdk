from __future__ import annotations

from pydantic import ConfigDict, EmailStr
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AccountForSnapshotResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int
    account_name: str
    email: EmailStr


class AccountForSnapshotResponseDict(TypedDict):
    id: int
    account_name: str
    email: EmailStr
