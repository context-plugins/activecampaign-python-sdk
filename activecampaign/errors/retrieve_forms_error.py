from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.forms403_error_retrieve_forms import Forms403ErrorRetrieveForms

RetrieveFormsErrorBody: TypeAlias = Forms403ErrorRetrieveForms | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveFormsError:
    def map(self, status_code: int, content: bytes) -> RetrieveFormsErrorBody:
        match status_code:
            case 403:
                return decode_json[Forms403ErrorRetrieveForms](content)
            case _:
                return RawError(status_code, content)


retrieve_forms_error_mapper: Final[ErrorMapper[RetrieveFormsErrorBody]] = _RetrieveFormsError()
