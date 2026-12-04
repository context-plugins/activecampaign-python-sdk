from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactMessage(SdkBaseModel):
    addresses: Optional[list[str]] = UNSET
    emails: Optional[list[str]] = UNSET
    ims: Optional[list[str]] = UNSET
    urls: Optional[list[str]] = UNSET
    name: Optional[dict[str, str | None]] = UNSET
    phones: Optional[list[str]] = UNSET
    org: Optional[dict[str, str | None]] = UNSET


class ContactMessageDict(TypedDict):
    addresses: NotRequired[list[str]]
    emails: NotRequired[list[str]]
    ims: NotRequired[list[str]]
    urls: NotRequired[list[str]]
    name: NotRequired[dict[str, str | None]]
    phones: NotRequired[list[str]]
    org: NotRequired[dict[str, str | None]]
