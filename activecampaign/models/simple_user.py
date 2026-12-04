from __future__ import annotations

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class SimpleUser(SdkBaseModel):
    first_name: Optional[str] = UNSET
    last_name: Optional[str] = UNSET
    email: EmailStr
    id: int
    profile_image: OptionalNullable[str] = UNSET
    role: OptionalNullable[int] = UNSET


class SimpleUserDict(TypedDict):
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    email: EmailStr
    id: int
    profile_image: NotRequired[str | None]
    role: NotRequired[int | None]
