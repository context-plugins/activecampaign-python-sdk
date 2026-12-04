from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_users_request import UserUsersRequest, UserUsersRequestDict


class UsersRequestUpdateUser(SdkBaseModel):
    user: Optional[UserUsersRequest] = UNSET


class UsersRequestUpdateUserDict(TypedDict):
    user: NotRequired[UserUsersRequestDict]
