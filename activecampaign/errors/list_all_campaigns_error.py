from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListAllCampaignsErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _ListAllCampaignsError:
    def map(self, status_code: int, content: bytes) -> ListAllCampaignsErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


list_all_campaigns_error_mapper: Final[ErrorMapper[ListAllCampaignsErrorBody]] = _ListAllCampaignsError()
