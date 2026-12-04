from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldOptionBulk422ErrorCreateCustomFieldOptions(SdkBaseModel):
    errors: Optional[str] = UNSET


class FieldOptionBulk422ErrorCreateCustomFieldOptionsDict(TypedDict):
    errors: NotRequired[str]
