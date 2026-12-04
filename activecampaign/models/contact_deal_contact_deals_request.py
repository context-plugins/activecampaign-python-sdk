from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContactDealContactDealsRequest(SdkBaseModel):
    deal: str
    """Deal's id"""

    contact: str
    """Contact's id"""


class ContactDealContactDealsRequestDict(TypedDict):
    deal: str
    contact: str
