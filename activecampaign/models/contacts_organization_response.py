from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization import Organization, OrganizationDict


class ContactsOrganizationResponse(SdkBaseModel):
    organization: Optional[Organization] = UNSET


class ContactsOrganizationResponseDict(TypedDict):
    organization: NotRequired[OrganizationDict]
