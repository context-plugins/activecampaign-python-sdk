from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.personalizations404_error_model import Personalizations404ErrorModel

RetrieveVariableErrorBody: TypeAlias = Personalizations404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveVariableError:
    def map(self, status_code: int, content: bytes) -> RetrieveVariableErrorBody:
        match status_code:
            case 404:
                return decode_json[Personalizations404ErrorModel](content)
            case _:
                return RawError(status_code, content)


retrieve_variable_error_mapper: Final[ErrorMapper[RetrieveVariableErrorBody]] = _RetrieveVariableError()
