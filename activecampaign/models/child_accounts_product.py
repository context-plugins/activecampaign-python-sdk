from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .unions.entitlements import Entitlements, EntitlementsDict


class ChildAccountsProduct(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    addon: OptionalNullable[bool] = UNSET
    code: str
    tier: str
    name: OptionalNullable[str] = UNSET
    version: OptionalNullable[int] = UNSET
    entitlements: Entitlements


class ChildAccountsProductDict(TypedDict):
    addon: NotRequired[bool | None]
    code: str
    tier: str
    name: NotRequired[str | None]
    version: NotRequired[int | None]
    entitlements: EntitlementsDict
