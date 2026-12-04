from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_tag import ContactTag, ContactTagDict


class ContactTagsRequest(SdkBaseModel):
    contact_tag: Optional[ContactTag] = Field(default=UNSET, alias="contactTag")


class ContactTagsRequestDict(TypedDict):
    contact_tag: NotRequired[ContactTagDict]
