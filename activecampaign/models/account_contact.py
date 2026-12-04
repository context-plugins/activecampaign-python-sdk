from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountContact(SdkBaseModel):
    account: int
    """Account ID"""

    contact: int
    """Contact ID"""

    job_title: Optional[str] = Field(default=UNSET, alias="jobTitle")
    """Job Title of the contact at the account"""


class AccountContactDict(TypedDict):
    account: int
    contact: int
    job_title: NotRequired[str]
