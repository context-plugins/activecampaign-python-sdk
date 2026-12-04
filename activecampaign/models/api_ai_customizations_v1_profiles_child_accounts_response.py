from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .child_account_profile_response import ChildAccountProfileResponse, ChildAccountProfileResponseDict


class ApiAiCustomizationsV1ProfilesChildAccountsResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    profile: OptionalNullable[ChildAccountProfileResponse] = UNSET


class ApiAiCustomizationsV1ProfilesChildAccountsResponseDict(TypedDict):
    profile: NotRequired[ChildAccountProfileResponseDict | None]
