from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_response import ApiErrorResponse

GetFilesQuotaStatusErrorBody: TypeAlias = ApiErrorResponse | Any | RawError


@dataclass(frozen=True, slots=True)
class _GetFilesQuotaStatusError:
    def map(self, status_code: int, content: bytes) -> GetFilesQuotaStatusErrorBody:
        match status_code:
            case 400 | 404:
                return decode_json[ApiErrorResponse](content)
            case 401:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_files_quota_status_error_mapper: Final[ErrorMapper[GetFilesQuotaStatusErrorBody]] = _GetFilesQuotaStatusError()
