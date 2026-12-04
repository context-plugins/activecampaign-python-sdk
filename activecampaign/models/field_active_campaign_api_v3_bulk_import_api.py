from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FieldActiveCampaignApiV3BulkImportApi(SdkBaseModel):
    id: int
    """The ID of the custom field. Custom fields must be referenced by the ID that ActiveCampaign assigns to them. You
    can retrieve the ID number for a custom field by using the "List all custom fields" API call."""

    value: str
    """The value of the custom field. Multiple values may be populated for multi-value fields by separating the
    different values by the double-pipe delimiter (“||”)."""


class FieldActiveCampaignApiV3BulkImportApiDict(TypedDict):
    id: int
    value: str
