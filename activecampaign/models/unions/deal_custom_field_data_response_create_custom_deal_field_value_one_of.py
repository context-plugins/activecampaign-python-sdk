from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..deal_custom_field_data_response_create_custom_deal_field_value import (
    DealCustomFieldDataResponseCreateCustomDealFieldValue,
    DealCustomFieldDataResponseCreateCustomDealFieldValueDict,
)
from ..deal_custom_field_data_response_create_custom_deal_field_value_with_errors_as_error_list import (
    DealCustomFieldDataResponseCreateCustomDealFieldValueWithErrorsAsErrorList,
    DealCustomFieldDataResponseCreateCustomDealFieldValueWithErrorsAsErrorListDict,
)

DealCustomFieldDataResponseCreateCustomDealFieldValueOneOf: TypeAlias = Annotated[
    (
        DealCustomFieldDataResponseCreateCustomDealFieldValue
        | DealCustomFieldDataResponseCreateCustomDealFieldValueWithErrorsAsErrorList
        | DealCustomFieldDataResponseCreateCustomDealFieldValueWithErrorsAsErrorList
        | DealCustomFieldDataResponseCreateCustomDealFieldValueWithErrorsAsErrorList
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]

DealCustomFieldDataResponseCreateCustomDealFieldValueOneOfDict: TypeAlias = (
    DealCustomFieldDataResponseCreateCustomDealFieldValueDict
    | DealCustomFieldDataResponseCreateCustomDealFieldValueWithErrorsAsErrorListDict
    | DealCustomFieldDataResponseCreateCustomDealFieldValueWithErrorsAsErrorListDict
    | DealCustomFieldDataResponseCreateCustomDealFieldValueWithErrorsAsErrorListDict
)
