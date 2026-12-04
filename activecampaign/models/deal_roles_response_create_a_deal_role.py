from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_role import DealRole, DealRoleDict


class DealRolesResponseCreateADealRole(SdkBaseModel):
    deal_role: Optional[DealRole] = Field(default=UNSET, alias="dealRole")


class DealRolesResponseCreateADealRoleDict(TypedDict):
    deal_role: NotRequired[DealRoleDict]
