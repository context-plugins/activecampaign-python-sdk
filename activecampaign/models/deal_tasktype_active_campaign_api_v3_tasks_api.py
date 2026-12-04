from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealTasktypeActiveCampaignApiV3TasksApi(SdkBaseModel):
    title: Optional[str] = UNSET
    """Deal task type's title. The title should be unique among deal task types."""


class DealTasktypeActiveCampaignApiV3TasksApiDict(TypedDict):
    title: NotRequired[str]
