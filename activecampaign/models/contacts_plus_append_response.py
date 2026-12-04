from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .plus_append import PlusAppend, PlusAppendDict


class ContactsPlusAppendResponse(SdkBaseModel):
    plus_append: Optional[PlusAppend] = Field(default=UNSET, alias="plusAppend")


class ContactsPlusAppendResponseDict(TypedDict):
    plus_append: NotRequired[PlusAppendDict]
