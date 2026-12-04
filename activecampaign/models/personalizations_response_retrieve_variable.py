from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .personalization_personalizations_response_retrieve_variable import (
    PersonalizationPersonalizationsResponseRetrieveVariable,
    PersonalizationPersonalizationsResponseRetrieveVariableDict,
)


class PersonalizationsResponseRetrieveVariable(SdkBaseModel):
    personalization: Optional[PersonalizationPersonalizationsResponseRetrieveVariable] = UNSET


class PersonalizationsResponseRetrieveVariableDict(TypedDict):
    personalization: NotRequired[PersonalizationPersonalizationsResponseRetrieveVariableDict]
