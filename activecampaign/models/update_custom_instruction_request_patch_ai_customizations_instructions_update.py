from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdate(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    is_enabled: bool


class UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateDict(TypedDict):
    is_enabled: bool
