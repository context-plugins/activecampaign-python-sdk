from __future__ import annotations

from pydantic import ConfigDict, EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .child_accounts_product import ChildAccountsProduct, ChildAccountsProductDict


class CreateAccountRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    account_name: str
    """Display name for the account"""

    cname: OptionalNullable[str] = UNSET
    """Custom domain (CNAME) for the account"""

    name: str
    """Contact or account owner name"""

    email: EmailStr
    """Primary account email"""

    notification: str
    """Notification email address for account-related alerts"""

    language: OptionalNullable[str] = UNSET
    """Account language name (e.g. polish, dutch, english)"""

    timezone: OptionalNullable[str] = UNSET
    """IANA timezone identifier (e.g. Europe/Amsterdam, America/New_York)"""

    snapshot: OptionalNullable[str] = UNSET
    """Deprecated. Use snapshot_id instead."""

    currency: OptionalNullable[str] = UNSET
    """Currency code (e.g. USD, PLN, EUR)"""

    billing_interval: int
    """Billing interval in months"""

    products: list[ChildAccountsProduct]
    """Product configuration. Array must be non-empty."""

    profile: OptionalNullable[str] = UNSET
    """Billing profile identifier. Go to update card/billing settings, copy the string_id from the URL."""

    country: str = "US"
    """ISO country code (e.g. US, PL, GB)"""

    snapshot_id: OptionalNullable[int] = UNSET
    """ID of the snapshot to clone from. Obtain from GET /api/child-account-snapshots/v1/ endpoint."""


class CreateAccountRequestDict(TypedDict):
    account_name: str
    cname: NotRequired[str | None]
    name: str
    email: EmailStr
    notification: str
    language: NotRequired[str | None]
    timezone: NotRequired[str | None]
    snapshot: NotRequired[str | None]
    currency: NotRequired[str | None]
    billing_interval: int
    products: list[ChildAccountsProductDict]
    profile: NotRequired[str | None]
    country: str
    snapshot_id: NotRequired[int | None]
