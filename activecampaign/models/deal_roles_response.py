from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_role import DealRole, DealRoleDict
from .meta_without_currencies import MetaWithoutCurrencies, MetaWithoutCurrenciesDict


class DealRolesResponse(SdkBaseModel):
    deal_roles: Optional[list[DealRole]] = Field(default=UNSET, alias="dealRoles")
    meta: Optional[MetaWithoutCurrencies] = UNSET


class DealRolesResponseDict(TypedDict):
    deal_roles: NotRequired[list[DealRoleDict]]
    meta: NotRequired[MetaWithoutCurrenciesDict]
