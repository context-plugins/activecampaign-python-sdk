from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user import User, UserDict


class UsersRequest(SdkBaseModel):
    user: Optional[User] = UNSET


class UsersRequestDict(TypedDict):
    user: NotRequired[UserDict]
