from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

EnableDisableSiteTrackingErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _EnableDisableSiteTrackingError:
    def map(self, status_code: int, content: bytes) -> EnableDisableSiteTrackingErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


enable_disable_site_tracking_error_mapper: Final[
    ErrorMapper[EnableDisableSiteTrackingErrorBody]
] = _EnableDisableSiteTrackingError()
