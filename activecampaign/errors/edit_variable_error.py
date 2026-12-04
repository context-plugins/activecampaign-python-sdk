from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.personalizations404_error_model import Personalizations404ErrorModel

EditVariableErrorBody: TypeAlias = Personalizations404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _EditVariableError:
    def map(self, status_code: int, content: bytes) -> EditVariableErrorBody:
        match status_code:
            case 404:
                return decode_json[Personalizations404ErrorModel](content)
            case _:
                return RawError(status_code, content)


edit_variable_error_mapper: Final[ErrorMapper[EditVariableErrorBody]] = _EditVariableError()
