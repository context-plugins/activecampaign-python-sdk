from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CustomInstructionResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int
    profile_id: int
    custom_instruction: str
    is_enabled: bool
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime


class CustomInstructionResponseDict(TypedDict):
    id: int
    profile_id: int
    custom_instruction: str
    is_enabled: bool
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
