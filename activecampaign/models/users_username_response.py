from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_with_phone import UserWithPhone, UserWithPhoneDict


class UsersUsernameResponse(SdkBaseModel):
    user: Optional[UserWithPhone] = UNSET


class UsersUsernameResponseDict(TypedDict):
    user: NotRequired[UserWithPhoneDict]
