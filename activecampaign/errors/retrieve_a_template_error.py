from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.templates404_error_retrieve_a_template import Templates404ErrorRetrieveATemplate

RetrieveATemplateErrorBody: TypeAlias = Templates404ErrorRetrieveATemplate | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveATemplateError:
    def map(self, status_code: int, content: bytes) -> RetrieveATemplateErrorBody:
        match status_code:
            case 404:
                return decode_json[Templates404ErrorRetrieveATemplate](content)
            case _:
                return RawError(status_code, content)


retrieve_a_template_error_mapper: Final[ErrorMapper[RetrieveATemplateErrorBody]] = _RetrieveATemplateError()
