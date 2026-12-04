from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_response import ApiErrorResponse

GetAiCustomizationsProfilesGetByChildAccountErrorBody: TypeAlias = ApiErrorResponse | Any | RawError


@dataclass(frozen=True, slots=True)
class _GetAiCustomizationsProfilesGetByChildAccountError:
    def map(self, status_code: int, content: bytes) -> GetAiCustomizationsProfilesGetByChildAccountErrorBody:
        match status_code:
            case 400 | 404:
                return decode_json[ApiErrorResponse](content)
            case 401:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_ai_customizations_profiles_get_by_child_account_error_mapper: Final[
    ErrorMapper[GetAiCustomizationsProfilesGetByChildAccountErrorBody]
] = _GetAiCustomizationsProfilesGetByChildAccountError()
