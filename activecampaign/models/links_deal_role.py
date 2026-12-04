from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksDealRole(SdkBaseModel):
    contact_deals: Optional[str] = Field(default=UNSET, alias="contactDeals")


class LinksDealRoleDict(TypedDict):
    contact_deals: NotRequired[str]
