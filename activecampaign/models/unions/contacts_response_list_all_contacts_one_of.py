from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..contacts_response_list_all_contacts import ContactsResponseListAllContacts, ContactsResponseListAllContactsDict
from ..contacts_response_list_all_contacts_with_score_values import (
    ContactsResponseListAllContactsWithScoreValues,
    ContactsResponseListAllContactsWithScoreValuesDict,
)

ContactsResponseListAllContactsOneOf: TypeAlias = Annotated[
    ContactsResponseListAllContacts | ContactsResponseListAllContactsWithScoreValues | Unknown,
    Field(union_mode="left_to_right"),
]

ContactsResponseListAllContactsOneOfDict: TypeAlias = (
    ContactsResponseListAllContactsDict | ContactsResponseListAllContactsWithScoreValuesDict
)
