from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..profile_response import ProfileResponse, ProfileResponseDict

Profiles: TypeAlias = Annotated[
    list[ProfileResponse] | dict[str, ProfileResponse] | Unknown, Field(union_mode="left_to_right")
]

ProfilesDict: TypeAlias = list[ProfileResponseDict] | dict[str, ProfileResponseDict]
