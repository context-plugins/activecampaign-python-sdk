from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

RetrieveLinksAssociatedCampaignErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveLinksAssociatedCampaignError:
    def map(self, status_code: int, content: bytes) -> RetrieveLinksAssociatedCampaignErrorBody:
        match status_code:
            case 404:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


retrieve_links_associated_campaign_error_mapper: Final[
    ErrorMapper[RetrieveLinksAssociatedCampaignErrorBody]
] = _RetrieveLinksAssociatedCampaignError()
