from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .personalization_personalizations_response import (
    PersonalizationPersonalizationsResponse,
    PersonalizationPersonalizationsResponseDict,
)


class PersonalizationsResponseCreateVariable(SdkBaseModel):
    personalization: Optional[PersonalizationPersonalizationsResponse] = UNSET


class PersonalizationsResponseCreateVariableDict(TypedDict):
    personalization: NotRequired[PersonalizationPersonalizationsResponseDict]
