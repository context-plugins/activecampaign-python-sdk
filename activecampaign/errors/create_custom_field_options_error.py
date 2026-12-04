from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.field_option_bulk422_error_create_custom_field_options import (
    FieldOptionBulk422ErrorCreateCustomFieldOptions,
)

CreateCustomFieldOptionsErrorBody: TypeAlias = FieldOptionBulk422ErrorCreateCustomFieldOptions | RawError


@dataclass(frozen=True, slots=True)
class _CreateCustomFieldOptionsError:
    def map(self, status_code: int, content: bytes) -> CreateCustomFieldOptionsErrorBody:
        match status_code:
            case 422:
                return decode_json[FieldOptionBulk422ErrorCreateCustomFieldOptions](content)
            case _:
                return RawError(status_code, content)


create_custom_field_options_error_mapper: Final[
    ErrorMapper[CreateCustomFieldOptionsErrorBody]
] = _CreateCustomFieldOptionsError()
