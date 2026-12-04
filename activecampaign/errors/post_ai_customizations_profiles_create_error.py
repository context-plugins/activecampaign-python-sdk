from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_response import ApiErrorResponse

PostAiCustomizationsProfilesCreateErrorBody: TypeAlias = ApiErrorResponse | Any | RawError


@dataclass(frozen=True, slots=True)
class _PostAiCustomizationsProfilesCreateError:
    def map(self, status_code: int, content: bytes) -> PostAiCustomizationsProfilesCreateErrorBody:
        match status_code:
            case 400 | 404 | 409 | 422:
                return decode_json[ApiErrorResponse](content)
            case 401:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


post_ai_customizations_profiles_create_error_mapper: Final[
    ErrorMapper[PostAiCustomizationsProfilesCreateErrorBody]
] = _PostAiCustomizationsProfilesCreateError()
