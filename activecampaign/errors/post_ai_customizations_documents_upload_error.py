from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_response import ApiErrorResponse

PostAiCustomizationsDocumentsUploadErrorBody: TypeAlias = ApiErrorResponse | Any | RawError


@dataclass(frozen=True, slots=True)
class _PostAiCustomizationsDocumentsUploadError:
    def map(self, status_code: int, content: bytes) -> PostAiCustomizationsDocumentsUploadErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiErrorResponse](content)
            case 401:
                return decode_json[Any](content)
            case 404 | 422:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


post_ai_customizations_documents_upload_error_mapper: Final[
    ErrorMapper[PostAiCustomizationsDocumentsUploadErrorBody]
] = _PostAiCustomizationsDocumentsUploadError()
