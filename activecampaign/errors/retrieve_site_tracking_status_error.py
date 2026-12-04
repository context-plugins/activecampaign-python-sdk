from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

RetrieveSiteTrackingStatusErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveSiteTrackingStatusError:
    def map(self, status_code: int, content: bytes) -> RetrieveSiteTrackingStatusErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


retrieve_site_tracking_status_error_mapper: Final[
    ErrorMapper[RetrieveSiteTrackingStatusErrorBody]
] = _RetrieveSiteTrackingStatusError()
