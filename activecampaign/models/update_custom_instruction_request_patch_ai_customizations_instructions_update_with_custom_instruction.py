from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateWithCustomInstruction(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    custom_instruction: str
    is_enabled: bool


class UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateWithCustomInstructionDict(TypedDict):
    custom_instruction: str
    is_enabled: bool
