from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..custom_instruction_response import CustomInstructionResponse, CustomInstructionResponseDict

DataActiveCampaignApiV3AccountsApi: TypeAlias = Annotated[
    list[CustomInstructionResponse] | dict[str, CustomInstructionResponse] | Unknown, Field(union_mode="left_to_right")
]

DataActiveCampaignApiV3AccountsApiDict: TypeAlias = (
    list[CustomInstructionResponseDict] | dict[str, CustomInstructionResponseDict]
)
