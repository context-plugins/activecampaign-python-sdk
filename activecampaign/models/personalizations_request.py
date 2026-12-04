from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .personalization_personalizations_request import (
    PersonalizationPersonalizationsRequest,
    PersonalizationPersonalizationsRequestDict,
)


class PersonalizationsRequest(SdkBaseModel):
    personalization: Optional[PersonalizationPersonalizationsRequest] = UNSET


class PersonalizationsRequestDict(TypedDict):
    personalization: NotRequired[PersonalizationPersonalizationsRequestDict]
