from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..fields_response_create_a_contact_custom_field import (
    FieldsResponseCreateAContactCustomField,
    FieldsResponseCreateAContactCustomFieldDict,
)

FieldsResponseCreateAContactCustomFieldOneOf: TypeAlias = Annotated[
    (
        FieldsResponseCreateAContactCustomField
        | FieldsResponseCreateAContactCustomField
        | FieldsResponseCreateAContactCustomField
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]

FieldsResponseCreateAContactCustomFieldOneOfDict: TypeAlias = (
    FieldsResponseCreateAContactCustomFieldDict
    | FieldsResponseCreateAContactCustomFieldDict
    | FieldsResponseCreateAContactCustomFieldDict
)
