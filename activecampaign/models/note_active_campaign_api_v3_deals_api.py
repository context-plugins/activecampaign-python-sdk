from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NoteActiveCampaignApiV3DealsApi(SdkBaseModel):
    note: str
    """The Deal note's content"""


class NoteActiveCampaignApiV3DealsApiDict(TypedDict):
    note: str
