from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class CreateCustomInstructionRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    custom_instruction: str
    """Custom instruction to be used for AI responses. It is validated to ensure it is safe for AI use."""

    is_enabled: OptionalNullable[bool] = UNSET


class CreateCustomInstructionRequestDict(TypedDict):
    custom_instruction: str
    is_enabled: NotRequired[bool | None]
