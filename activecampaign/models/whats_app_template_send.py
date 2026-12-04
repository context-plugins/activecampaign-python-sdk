from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WhatsAppTemplateSend(SdkBaseModel):
    variables: Optional[list[str]] = UNSET
    """An array of variables to be used in the WhatsApp Template. Variables are taken in order HEADER, BODY and BUTTONs.
    (e.g. position 0 corresponds to the HEADER (if it exists) or variable {{1}}, position 1 to variable {{2}} and so
    on."""

    phone: str
    """The phone number to send the WhatsApp Template to."""


class WhatsAppTemplateSendDict(TypedDict):
    variables: NotRequired[list[str]]
    phone: str
