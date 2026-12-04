from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.fields403_error_model import Fields403ErrorModel

UpdateAFieldErrorBody: TypeAlias = Fields403ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _UpdateAFieldError:
    def map(self, status_code: int, content: bytes) -> UpdateAFieldErrorBody:
        match status_code:
            case 403:
                return decode_json[Fields403ErrorModel](content)
            case _:
                return RawError(status_code, content)


update_a_field_error_mapper: Final[ErrorMapper[UpdateAFieldErrorBody]] = _UpdateAFieldError()
