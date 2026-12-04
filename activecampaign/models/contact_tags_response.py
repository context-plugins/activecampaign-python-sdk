from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_tag_contact_tags_response import ContactTagContactTagsResponse, ContactTagContactTagsResponseDict


class ContactTagsResponse(SdkBaseModel):
    contact_tag: Optional[ContactTagContactTagsResponse] = Field(default=UNSET, alias="contactTag")


class ContactTagsResponseDict(TypedDict):
    contact_tag: NotRequired[ContactTagContactTagsResponseDict]
