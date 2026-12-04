from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.fields404_error_delete_a_field import Fields404ErrorDeleteAField

DeleteAFieldErrorBody: TypeAlias = Fields404ErrorDeleteAField | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAFieldError:
    def map(self, status_code: int, content: bytes) -> DeleteAFieldErrorBody:
        match status_code:
            case 404:
                return decode_json[Fields404ErrorDeleteAField](content)
            case _:
                return RawError(status_code, content)


delete_a_field_error_mapper: Final[ErrorMapper[DeleteAFieldErrorBody]] = _DeleteAFieldError()
