from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.campaign400_error_create_campaign import Campaign400ErrorCreateCampaign

CreateCampaignErrorBody: TypeAlias = Campaign400ErrorCreateCampaign | RawError


@dataclass(frozen=True, slots=True)
class _CreateCampaignError:
    def map(self, status_code: int, content: bytes) -> CreateCampaignErrorBody:
        match status_code:
            case 400:
                return decode_json[Campaign400ErrorCreateCampaign](content)
            case _:
                return RawError(status_code, content)


create_campaign_error_mapper: Final[ErrorMapper[CreateCampaignErrorBody]] = _CreateCampaignError()
