from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_contacts_response_list_all_contacts_with_score_values import (
    ContactContactsResponseListAllContactsWithScoreValues,
    ContactContactsResponseListAllContactsWithScoreValuesDict,
)
from .meta_contacts_response import MetaContactsResponse, MetaContactsResponseDict


class ContactsResponseListAllContactsWithScoreValues(SdkBaseModel):
    score_values: Optional[list[Any]] = Field(default=UNSET, alias="scoreValues")
    contacts: Optional[list[ContactContactsResponseListAllContactsWithScoreValues]] = UNSET
    meta: Optional[MetaContactsResponse] = UNSET


class ContactsResponseListAllContactsWithScoreValuesDict(TypedDict):
    score_values: NotRequired[list[Any]]
    contacts: NotRequired[list[ContactContactsResponseListAllContactsWithScoreValuesDict]]
    meta: NotRequired[MetaContactsResponseDict]
