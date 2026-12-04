from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .calendar_with_userid import CalendarWithUserid, CalendarWithUseridDict
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)


class CalendarsResponseListAllCalendarFeeds(SdkBaseModel):
    calendars: Optional[list[CalendarWithUserid]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class CalendarsResponseListAllCalendarFeedsDict(TypedDict):
    calendars: NotRequired[list[CalendarWithUseridDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]
