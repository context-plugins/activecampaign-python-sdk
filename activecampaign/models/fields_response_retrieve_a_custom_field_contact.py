from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_fields_response_retrieve_a_custom_field_contact import (
    FieldFieldsResponseRetrieveACustomFieldContact,
    FieldFieldsResponseRetrieveACustomFieldContactDict,
)
from .field_rel import FieldRel, FieldRelDict


class FieldsResponseRetrieveACustomFieldContact(SdkBaseModel):
    field_options: Optional[list[Any]] = Field(default=UNSET, alias="fieldOptions")
    field_rels: Optional[list[FieldRel]] = Field(default=UNSET, alias="fieldRels")
    field: Optional[FieldFieldsResponseRetrieveACustomFieldContact] = UNSET


class FieldsResponseRetrieveACustomFieldContactDict(TypedDict):
    field_options: NotRequired[list[Any]]
    field_rels: NotRequired[list[FieldRelDict]]
    field: NotRequired[FieldFieldsResponseRetrieveACustomFieldContactDict]
