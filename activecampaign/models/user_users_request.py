from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserUsersRequest(SdkBaseModel):
    username: Optional[str] = UNSET
    """Username. Username cannot be changed!"""

    password: Optional[str] = UNSET
    """Password. Example: 'newpassword'"""

    email: Optional[str] = UNSET
    """Email address of the user. Example: 'test@example.com'"""

    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    """First name of the user. Example: 'FirstName'"""

    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    """Last name of the user. Example: 'LastName'"""

    group: Optional[int] = UNSET
    """Assign to Groups"""


class UserUsersRequestDict(TypedDict):
    username: NotRequired[str]
    password: NotRequired[str]
    email: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    group: NotRequired[int]
