from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountCustomFieldMetum(SdkBaseModel):
    field_label: str = Field(alias="fieldLabel")
    """Name of the field"""

    field_type: str = Field(alias="fieldType")
    """Type of field. Possible values are: ``text``, ``textarea``, ``date``, ``datetime``, ``dropdown``,
    ``multiselect``, ``radio``, ``checkbox``, ``hidden``, ``currency``, or ``number``."""

    field_options: Optional[list[str]] = Field(default=UNSET, alias="fieldOptions")
    """Options for the field. Only necessary if ``field_type`` is ``dropdown``, ``multiselect``, ``radio``, or
    ``checkbox``."""

    field_default: Optional[str] = Field(default=UNSET, alias="fieldDefault")
    """Default value of the field"""

    field_default_currency: Optional[str] = Field(default=UNSET, alias="fieldDefaultCurrency")
    """The 3-letter currency code of the default currency for the field. Only necessary if ``field_type`` is
    ``currency``."""

    is_form_visible: Optional[bool] = Field(default=UNSET, alias="isFormVisible")
    """Whether or not the field is visible on forms"""

    display_order: Optional[int] = Field(default=UNSET, alias="displayOrder")
    """Order for displaying the field on Manage Fields page and deal profiles"""


class AccountCustomFieldMetumDict(TypedDict):
    field_label: str
    field_type: str
    field_options: NotRequired[list[str]]
    field_default: NotRequired[str]
    field_default_currency: NotRequired[str]
    is_form_visible: NotRequired[bool]
    display_order: NotRequired[int]
