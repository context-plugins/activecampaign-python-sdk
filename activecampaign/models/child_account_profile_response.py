from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ChildAccountProfileResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int
    reseller_id: int
    name: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime


class ChildAccountProfileResponseDict(TypedDict):
    id: int
    reseller_id: int
    name: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
