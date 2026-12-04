from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CampaignsEditRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """Campaign name"""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Campaign type"""

    segment_id: Optional[str] = Field(default=UNSET, alias="segmentId")
    """Id of selected segment. Both integer segment id's and string based segment id's are supported."""

    address_id: Optional[int] = Field(default=UNSET, alias="addressId")
    """Id of selected address"""

    list_ids: Optional[list[int]] = Field(default=UNSET, alias="listIds")
    """Array of selected lists ids"""

    reply_tracking_enabled: Optional[bool] = Field(default=UNSET, alias="replyTrackingEnabled")
    """Turn on/off reply tracking"""

    link_tracking_enabled: Optional[bool] = Field(default=UNSET, alias="linkTrackingEnabled")
    """Turn on/off link tracking"""

    google_analytics_link_tracking_enabled: Optional[bool] = Field(
        default=UNSET, alias="googleAnalyticsLinkTrackingEnabled"
    )
    """Turn on/off google analytics link tracking"""

    google_analytics_campaign_name: Optional[str] = Field(default=UNSET, alias="googleAnalyticsCampaignName")
    """Name of campaign in google analytics"""

    read_tracking_enabled: Optional[bool] = Field(default=UNSET, alias="readTrackingEnabled")
    """Turn on/off read tracking"""

    send_to_existing_subscribers: Optional[bool] = Field(default=UNSET, alias="sendToExistingSubscribers")
    """Should send only to existing customers"""

    can_split_content: Optional[bool] = Field(default=UNSET, alias="canSplitContent")
    """Campaign can contains split content"""

    recurring: Optional[bool] = UNSET
    """Is campaign recurring"""

    responder_days_offset: Optional[int] = Field(default=UNSET, alias="responderDaysOffset")
    """Determine value of responder offset in days"""

    responder_hours_offset: Optional[int] = Field(default=UNSET, alias="responderHoursOffset")
    """Determine value of responder offset in hours"""

    scheduled_date: Optional[str] = Field(default=UNSET, alias="scheduledDate")
    """Date of sending"""

    reminder_field: Optional[str] = Field(default=UNSET, alias="reminderField")
    """Field basic on witch reminder will be triggered"""

    reminder_offset: Optional[int] = Field(default=UNSET, alias="reminderOffset")
    """Value of reminder offset"""

    reminder_offset_type: Optional[str] = Field(default=UNSET, alias="reminderOffsetType")
    """Type of reminder offset"""

    reminder_type: Optional[str] = Field(default=UNSET, alias="reminderType")
    """Format of reminder date"""

    rss_interval: Optional[int] = Field(default=UNSET, alias="rssInterval")
    """Interval for RSS"""

    split_type: Optional[str] = Field(default=UNSET, alias="splitType")
    """Type of split campaign"""

    split_winner_wait_period: Optional[int] = Field(default=UNSET, alias="splitWinnerWaitPeriod")
    """Period wait time"""

    split_winner_wait_period_type: Optional[str] = Field(default=UNSET, alias="splitWinnerWaitPeriodType")
    """Determine period type"""

    public_campaign_archive: Optional[bool] = Field(default=UNSET, alias="publicCampaignArchive")
    """Is campaign public"""


class CampaignsEditRequestDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
    segment_id: NotRequired[str]
    address_id: NotRequired[int]
    list_ids: NotRequired[list[int]]
    reply_tracking_enabled: NotRequired[bool]
    link_tracking_enabled: NotRequired[bool]
    google_analytics_link_tracking_enabled: NotRequired[bool]
    google_analytics_campaign_name: NotRequired[str]
    read_tracking_enabled: NotRequired[bool]
    send_to_existing_subscribers: NotRequired[bool]
    can_split_content: NotRequired[bool]
    recurring: NotRequired[bool]
    responder_days_offset: NotRequired[int]
    responder_hours_offset: NotRequired[int]
    scheduled_date: NotRequired[str]
    reminder_field: NotRequired[str]
    reminder_offset: NotRequired[int]
    reminder_offset_type: NotRequired[str]
    reminder_type: NotRequired[str]
    rss_interval: NotRequired[int]
    split_type: NotRequired[str]
    split_winner_wait_period: NotRequired[int]
    split_winner_wait_period_type: NotRequired[str]
    public_campaign_archive: NotRequired[bool]
