from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_model import FieldModel, FieldModelDict


class DealActiveCampaignApiV3DealsApi(SdkBaseModel):
    title: str
    """Deal's title."""

    description: Optional[str] = UNSET
    """Deal's description"""

    account: str
    """Deal’s account id. Required if ``deal.contact`` is not provided."""

    contact: str
    """Deal's primary contact's id. Required if ``deal.account`` is not provided."""

    value: int
    """Deal's value in cents. (i.e. $456.78 => 45678). Must be greater than or equal to zero."""

    currency: str
    """Deal's currency in 3-digit ISO format, lowercased."""

    group: str
    """Deal's pipeline id. Required if ``deal.stage`` is not provided. If ``deal.group`` is not provided, the stage's
    pipeline will be assigned to the deal automatically."""

    stage: str
    """Deal's stage id. Required if ``deal.group`` is not provided. If ``deal.stage`` is not provided, the deal will be
    assigned with the first stage in the pipeline provided in ``deal.group``."""

    owner: str
    """Deal's owner id. Required if pipeline's auto-assign option is disabled."""

    percent: Optional[int] = UNSET
    """Deal's percentage."""

    status: int = 0
    """Deal's status. See `available values <ref:deal>`__."""

    fields: Optional[list[FieldModel]] = UNSET
    """Deal's custom field values ``{customFieldId: string, fieldValue: string, fieldCurrency?:string}[]``"""


class DealActiveCampaignApiV3DealsApiDict(TypedDict):
    title: str
    description: NotRequired[str]
    account: str
    contact: str
    value: int
    currency: str
    group: str
    stage: str
    owner: str
    percent: NotRequired[int]
    status: NotRequired[int]
    fields: NotRequired[list[FieldModelDict]]
