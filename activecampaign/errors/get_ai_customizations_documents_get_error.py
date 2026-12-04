from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_response import ApiErrorResponse

GetAiCustomizationsDocumentsGetErrorBody: TypeAlias = ApiErrorResponse | Any | RawError


@dataclass(frozen=True, slots=True)
class _GetAiCustomizationsDocumentsGetError:
    def map(self, status_code: int, content: bytes) -> GetAiCustomizationsDocumentsGetErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiErrorResponse](content)
            case 401:
                return decode_json[Any](content)
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_ai_customizations_documents_get_error_mapper: Final[
    ErrorMapper[GetAiCustomizationsDocumentsGetErrorBody]
] = _GetAiCustomizationsDocumentsGetError()
