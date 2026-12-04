from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_contact_with_created_timestamp import (
    AccountContactWithCreatedTimestamp,
    AccountContactWithCreatedTimestampDict,
)
from .meta_account_contacts_response_retrieve_an_association import (
    MetaAccountContactsResponseRetrieveAnAssociation,
    MetaAccountContactsResponseRetrieveAnAssociationDict,
)


class AccountContactsResponseRetrieveAnAssociation(SdkBaseModel):
    account_contact: Optional[AccountContactWithCreatedTimestamp] = Field(default=UNSET, alias="accountContact")
    meta: Optional[MetaAccountContactsResponseRetrieveAnAssociation] = UNSET


class AccountContactsResponseRetrieveAnAssociationDict(TypedDict):
    account_contact: NotRequired[AccountContactWithCreatedTimestampDict]
    meta: NotRequired[MetaAccountContactsResponseRetrieveAnAssociationDict]
