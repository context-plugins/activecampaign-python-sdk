from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_group import UserGroup, UserGroupDict
from .user_users_response_update_user import UserUsersResponseUpdateUser, UserUsersResponseUpdateUserDict


class UsersResponseUpdateUser(SdkBaseModel):
    user_groups: Optional[list[UserGroup]] = Field(default=UNSET, alias="userGroups")
    user: Optional[UserUsersResponseUpdateUser] = UNSET


class UsersResponseUpdateUserDict(TypedDict):
    user_groups: NotRequired[list[UserGroupDict]]
    user: NotRequired[UserUsersResponseUpdateUserDict]
