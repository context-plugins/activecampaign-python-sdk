from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.type_partners_crm_sync_api import TypePartnersCrmSyncApiOrStr


class UpsertPipelineSyncTargetRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    type_: OptionalNullable[TypePartnersCrmSyncApiOrStr] = Field(default=UNSET, alias="type")
    account_ids: OptionalNullable[list[int]] = UNSET
    label_ids: OptionalNullable[list[int]] = UNSET


class UpsertPipelineSyncTargetRequestDict(TypedDict):
    type_: NotRequired[TypePartnersCrmSyncApiOrStr | None]
    account_ids: NotRequired[list[int] | None]
    label_ids: NotRequired[list[int] | None]
