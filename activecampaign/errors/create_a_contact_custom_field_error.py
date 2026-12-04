from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.fields403_error_model import Fields403ErrorModel
from ..models.unions.fields_response_create_a_contact_custom_field_one_of import (
    FieldsResponseCreateAContactCustomFieldOneOf,
)

CreateAContactCustomFieldErrorBody: TypeAlias = (
    Fields403ErrorModel | FieldsResponseCreateAContactCustomFieldOneOf | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateAContactCustomFieldError:
    def map(self, status_code: int, content: bytes) -> CreateAContactCustomFieldErrorBody:
        match status_code:
            case 403:
                return decode_json[Fields403ErrorModel](content)
            case 422:
                return decode_json[FieldsResponseCreateAContactCustomFieldOneOf](content)
            case _:
                return RawError(status_code, content)


create_a_contact_custom_field_error_mapper: Final[
    ErrorMapper[CreateAContactCustomFieldErrorBody]
] = _CreateAContactCustomFieldError()
