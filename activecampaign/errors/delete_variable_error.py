from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.personalizations400_error_delete_variable import Personalizations400ErrorDeleteVariable

DeleteVariableErrorBody: TypeAlias = Personalizations400ErrorDeleteVariable | RawError


@dataclass(frozen=True, slots=True)
class _DeleteVariableError:
    def map(self, status_code: int, content: bytes) -> DeleteVariableErrorBody:
        match status_code:
            case 400:
                return decode_json[Personalizations400ErrorDeleteVariable](content)
            case _:
                return RawError(status_code, content)


delete_variable_error_mapper: Final[ErrorMapper[DeleteVariableErrorBody]] = _DeleteVariableError()
