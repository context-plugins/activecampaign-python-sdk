from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.field_values403_error_model import FieldValues403ErrorModel

CreateFieldvalueErrorBody: TypeAlias = FieldValues403ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _CreateFieldvalueError:
    def map(self, status_code: int, content: bytes) -> CreateFieldvalueErrorBody:
        match status_code:
            case 403:
                return decode_json[FieldValues403ErrorModel](content)
            case _:
                return RawError(status_code, content)


create_fieldvalue_error_mapper: Final[ErrorMapper[CreateFieldvalueErrorBody]] = _CreateFieldvalueError()
