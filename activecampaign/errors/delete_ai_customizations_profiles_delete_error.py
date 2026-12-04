from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_response import ApiErrorResponse

DeleteAiCustomizationsProfilesDeleteErrorBody: TypeAlias = ApiErrorResponse | Any | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAiCustomizationsProfilesDeleteError:
    def map(self, status_code: int, content: bytes) -> DeleteAiCustomizationsProfilesDeleteErrorBody:
        match status_code:
            case 400 | 404:
                return decode_json[ApiErrorResponse](content)
            case 401:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


delete_ai_customizations_profiles_delete_error_mapper: Final[
    ErrorMapper[DeleteAiCustomizationsProfilesDeleteErrorBody]
] = _DeleteAiCustomizationsProfilesDeleteError()
