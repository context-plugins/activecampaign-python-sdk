from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..update_custom_instruction_request import UpdateCustomInstructionRequest, UpdateCustomInstructionRequestDict
from ..update_custom_instruction_request_patch_ai_customizations_instructions_update import (
    UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdate,
    UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateDict,
)
from ..update_custom_instruction_request_patch_ai_customizations_instructions_update_with_custom_instruction import (
    UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateWithCustomInstruction,
    UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateWithCustomInstructionDict,
)

UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOf: TypeAlias = Annotated[
    (
        UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateWithCustomInstruction
        | UpdateCustomInstructionRequest
        | UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdate
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]
"""At least one of custom_instruction or is_enabled must be provided."""

UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOfDict: TypeAlias = (
    UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateWithCustomInstructionDict
    | UpdateCustomInstructionRequestDict
    | UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateDict
)
