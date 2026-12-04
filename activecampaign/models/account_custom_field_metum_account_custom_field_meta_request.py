from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountCustomFieldMetumAccountCustomFieldMetaRequest(SdkBaseModel):
    field_label: Optional[str] = Field(default=UNSET, alias="fieldLabel")
    """Name of the field"""

    field_options: Optional[list[str]] = Field(default=UNSET, alias="fieldOptions")
    """Options for the field. Only necessary if field_type is dropdown, multiselect, radio, or checkbox."""

    field_default: Optional[str] = Field(default=UNSET, alias="fieldDefault")
    """Default value of the field"""

    is_form_visible: Optional[bool] = Field(default=UNSET, alias="isFormVisible")
    """Whether or not the field is visible on forms"""

    display_order: Optional[int] = Field(default=UNSET, alias="displayOrder")
    """Order for displaying the field on Manage Fields page and deal profiles"""


class AccountCustomFieldMetumAccountCustomFieldMetaRequestDict(TypedDict):
    field_label: NotRequired[str]
    field_options: NotRequired[list[str]]
    field_default: NotRequired[str]
    is_form_visible: NotRequired[bool]
    display_order: NotRequired[int]
