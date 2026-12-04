from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EcomCustomer(SdkBaseModel):
    connectionid: str
    """The id of the connection object for the service where the customer originates."""

    externalid: str
    """The id of the customer in the external service."""

    email: str
    """The email address of the customer."""

    accepts_marketing: Optional[str] = Field(default=UNSET, alias="acceptsMarketing")
    """Indication of whether customer has opt-ed in to marketing communications. 0 = not opted-in, 1 = opted-in. A value
    of 0 means the contact will match the "Has not opted in to marketing" segment condition and a value of 1 means the
    contact will match the "Has opted in to marketing" segment condition."""


class EcomCustomerDict(TypedDict):
    connectionid: str
    externalid: str
    email: str
    accepts_marketing: NotRequired[str]
