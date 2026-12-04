from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_response import ApiErrorResponse

PatchAiCustomizationsProfilesUpdateErrorBody: TypeAlias = ApiErrorResponse | Any | RawError


@dataclass(frozen=True, slots=True)
class _PatchAiCustomizationsProfilesUpdateError:
    def map(self, status_code: int, content: bytes) -> PatchAiCustomizationsProfilesUpdateErrorBody:
        match status_code:
            case 400 | 404 | 409 | 422:
                return decode_json[ApiErrorResponse](content)
            case 401:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


patch_ai_customizations_profiles_update_error_mapper: Final[
    ErrorMapper[PatchAiCustomizationsProfilesUpdateErrorBody]
] = _PatchAiCustomizationsProfilesUpdateError()
