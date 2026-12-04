from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_response import ApiErrorResponse

PatchAiCustomizationsProfilesAssignAccountsErrorBody: TypeAlias = ApiErrorResponse | Any | RawError


@dataclass(frozen=True, slots=True)
class _PatchAiCustomizationsProfilesAssignAccountsError:
    def map(self, status_code: int, content: bytes) -> PatchAiCustomizationsProfilesAssignAccountsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 422:
                return decode_json[ApiErrorResponse](content)
            case 401:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


patch_ai_customizations_profiles_assign_accounts_error_mapper: Final[
    ErrorMapper[PatchAiCustomizationsProfilesAssignAccountsErrorBody]
] = _PatchAiCustomizationsProfilesAssignAccountsError()
