from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.field_values403_error_model import FieldValues403ErrorModel

DeleteAFieldvalue1ErrorBody: TypeAlias = FieldValues403ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAFieldvalue1Error:
    def map(self, status_code: int, content: bytes) -> DeleteAFieldvalue1ErrorBody:
        match status_code:
            case 403:
                return decode_json[FieldValues403ErrorModel](content)
            case _:
                return RawError(status_code, content)


delete_a_fieldvalue1_error_mapper: Final[ErrorMapper[DeleteAFieldvalue1ErrorBody]] = _DeleteAFieldvalue1Error()
