from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateProfileRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str


class UpdateProfileRequestDict(TypedDict):
    name: str
