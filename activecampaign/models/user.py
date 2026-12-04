from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class User(SdkBaseModel):
    username: Optional[str] = UNSET
    """Username"""

    email: Optional[str] = UNSET
    """Email address"""

    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    """First name"""

    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    """Last name"""

    group: Optional[int] = UNSET
    """Group ID"""

    password: Optional[str] = UNSET
    """Plain text password"""


class UserDict(TypedDict):
    username: NotRequired[str]
    email: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    group: NotRequired[int]
    password: NotRequired[str]
