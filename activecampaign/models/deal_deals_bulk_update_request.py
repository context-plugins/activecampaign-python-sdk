from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealDealsBulkUpdateRequest(SdkBaseModel):
    id: Optional[str] = UNSET
    """id of the Deal"""

    owner_id: Optional[str] = Field(default=UNSET, alias="ownerId")
    """id of the Deal's Owner"""


class DealDealsBulkUpdateRequestDict(TypedDict):
    id: NotRequired[str]
    owner_id: NotRequired[str]
