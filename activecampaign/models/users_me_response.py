from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_with_phone import UserWithPhone, UserWithPhoneDict


class UsersMeResponse(SdkBaseModel):
    user: Optional[UserWithPhone] = UNSET


class UsersMeResponseDict(TypedDict):
    user: NotRequired[UserWithPhoneDict]
