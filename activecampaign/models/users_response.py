from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_users_response import UserUsersResponse, UserUsersResponseDict


class UsersResponse(SdkBaseModel):
    user: Optional[UserUsersResponse] = UNSET


class UsersResponseDict(TypedDict):
    user: NotRequired[UserUsersResponseDict]
