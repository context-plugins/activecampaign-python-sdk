from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactDealContactDealsRequestUpdateASecondaryContact(SdkBaseModel):
    deal: Optional[str] = UNSET
    """Deal's id"""

    contact: Optional[str] = UNSET
    """Contact's id"""

    role: Optional[int] = UNSET
    """role id to associate with the contact"""


class ContactDealContactDealsRequestUpdateASecondaryContactDict(TypedDict):
    deal: NotRequired[str]
    contact: NotRequired[str]
    role: NotRequired[int]
