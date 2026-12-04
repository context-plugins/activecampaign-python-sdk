from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unions.profiles import Profiles, ProfilesDict


class ProfileListResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    profiles: Profiles


class ProfileListResponseDict(TypedDict):
    profiles: ProfilesDict
