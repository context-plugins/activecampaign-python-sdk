from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateCustomInstructionResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int


class CreateCustomInstructionResponseDict(TypedDict):
    id: int
