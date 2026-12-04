from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .whats_app_template_simple_read import WhatsAppTemplateSimpleRead, WhatsAppTemplateSimpleReadDict


class PaginatedWhatsAppTemplateSimpleReadList(SdkBaseModel):
    count: int
    next: OptionalNullable[str] = UNSET
    previous: OptionalNullable[str] = UNSET
    results: list[WhatsAppTemplateSimpleRead]


class PaginatedWhatsAppTemplateSimpleReadListDict(TypedDict):
    count: int
    next: NotRequired[str | None]
    previous: NotRequired[str | None]
    results: list[WhatsAppTemplateSimpleReadDict]
