from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .personalization_personalizations_response_edit_variable import (
    PersonalizationPersonalizationsResponseEditVariable,
    PersonalizationPersonalizationsResponseEditVariableDict,
)


class PersonalizationsResponseEditVariable(SdkBaseModel):
    personalization: Optional[PersonalizationPersonalizationsResponseEditVariable] = UNSET


class PersonalizationsResponseEditVariableDict(TypedDict):
    personalization: NotRequired[PersonalizationPersonalizationsResponseEditVariableDict]
