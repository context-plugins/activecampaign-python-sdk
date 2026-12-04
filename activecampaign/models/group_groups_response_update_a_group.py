from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_group import LinksGroup, LinksGroupDict


class GroupGroupsResponseUpdateAGroup(SdkBaseModel):
    title: Optional[str] = UNSET
    descript: Optional[str] = UNSET
    unsubscribelink: Optional[str] = UNSET
    optinconfirm: Optional[str] = UNSET
    p_admin: Optional[str] = UNSET
    pg_list_add: int = Field(default=0, alias="pgListAdd")
    pg_list_edit: int = Field(default=0, alias="pgListEdit")
    pg_list_delete: int = Field(default=0, alias="pgListDelete")
    pg_list_headers: int = Field(default=0, alias="pgListHeaders")
    pg_list_emailaccount: int = Field(default=0, alias="pgListEmailaccount")
    pg_list_bounce: int = Field(default=0, alias="pgListBounce")
    pg_message_add: int = Field(default=0, alias="pgMessageAdd")
    pg_message_edit: int = Field(default=0, alias="pgMessageEdit")
    pg_message_delete: int = Field(default=0, alias="pgMessageDelete")
    pg_message_send: int = Field(default=0, alias="pgMessageSend")
    pg_contact_add: int = Field(default=0, alias="pgContactAdd")
    pg_contact_edit: int = Field(default=0, alias="pgContactEdit")
    pg_contact_delete: int = Field(default=0, alias="pgContactDelete")
    pg_contact_merge: int = Field(default=0, alias="pgContactMerge")
    pg_contact_import: int = Field(default=0, alias="pgContactImport")
    pg_contact_approve: int = Field(default=0, alias="pgContactApprove")
    pg_contact_export: int = Field(default=0, alias="pgContactExport")
    pg_contact_sync: int = Field(default=0, alias="pgContactSync")
    pg_contact_filters: int = Field(default=0, alias="pgContactFilters")
    pg_contact_actions: int = Field(default=0, alias="pgContactActions")
    pg_contact_fields: int = Field(default=0, alias="pgContactFields")
    pg_user_add: Optional[str] = UNSET
    pg_user_edit: Optional[str] = UNSET
    pg_user_delete: Optional[str] = UNSET
    pg_group_add: int = Field(default=0, alias="pgGroupAdd")
    pg_group_edit: int = Field(default=0, alias="pgGroupEdit")
    pg_group_delete: int = Field(default=0, alias="pgGroupDelete")
    pg_template_add: int = Field(default=0, alias="pgTemplateAdd")
    pg_template_edit: int = Field(default=0, alias="pgTemplateEdit")
    pg_template_delete: int = Field(default=0, alias="pgTemplateDelete")
    pg_personalization_add: int = Field(default=0, alias="pgPersonalizationAdd")
    pg_personalization_edit: int = Field(default=0, alias="pgPersonalizationEdit")
    pg_personalization_delete: int = Field(default=0, alias="pgPersonalizationDelete")
    pg_automation_manage: int = Field(default=0, alias="pgAutomationManage")
    pg_form_edit: int = Field(default=0, alias="pgFormEdit")
    pg_reports_campaign: int = Field(default=0, alias="pgReportsCampaign")
    pg_reports_list: int = Field(default=0, alias="pgReportsList")
    pg_reports_user: int = Field(default=0, alias="pgReportsUser")
    pg_reports_trend: int = Field(default=0, alias="pgReportsTrend")
    pg_startup_reports: int = Field(default=0, alias="pgStartupReports")
    pg_startup_gettingstarted: int = Field(default=0, alias="pgStartupGettingstarted")
    pg_deal: int = Field(default=0, alias="pgDeal")
    pg_deal_delete: int = Field(default=0, alias="pgDealDelete")
    pg_deal_reassign: int = Field(default=0, alias="pgDealReassign")
    pg_deal_group_add: int = Field(default=0, alias="pgDealGroupAdd")
    pg_deal_group_edit: int = Field(default=0, alias="pgDealGroupEdit")
    pg_deal_group_delete: int = Field(default=0, alias="pgDealGroupDelete")
    pg_saved_responses_manage: int = Field(default=0, alias="pgSavedResponsesManage")
    sdate: Optional[str] = UNSET
    req_approval: int = Field(default=0, alias="reqApproval")
    req_approval1st: int = Field(default=0, alias="reqApproval1st")
    req_approval_notify: Optional[str] = Field(default=UNSET, alias="reqApprovalNotify")
    socialdata: Optional[str] = UNSET
    links: Optional[LinksGroup] = UNSET
    id: Optional[str] = UNSET


class GroupGroupsResponseUpdateAGroupDict(TypedDict):
    title: NotRequired[str]
    descript: NotRequired[str]
    unsubscribelink: NotRequired[str]
    optinconfirm: NotRequired[str]
    p_admin: NotRequired[str]
    pg_list_add: NotRequired[int]
    pg_list_edit: NotRequired[int]
    pg_list_delete: NotRequired[int]
    pg_list_headers: NotRequired[int]
    pg_list_emailaccount: NotRequired[int]
    pg_list_bounce: NotRequired[int]
    pg_message_add: NotRequired[int]
    pg_message_edit: NotRequired[int]
    pg_message_delete: NotRequired[int]
    pg_message_send: NotRequired[int]
    pg_contact_add: NotRequired[int]
    pg_contact_edit: NotRequired[int]
    pg_contact_delete: NotRequired[int]
    pg_contact_merge: NotRequired[int]
    pg_contact_import: NotRequired[int]
    pg_contact_approve: NotRequired[int]
    pg_contact_export: NotRequired[int]
    pg_contact_sync: NotRequired[int]
    pg_contact_filters: NotRequired[int]
    pg_contact_actions: NotRequired[int]
    pg_contact_fields: NotRequired[int]
    pg_user_add: NotRequired[str]
    pg_user_edit: NotRequired[str]
    pg_user_delete: NotRequired[str]
    pg_group_add: NotRequired[int]
    pg_group_edit: NotRequired[int]
    pg_group_delete: NotRequired[int]
    pg_template_add: NotRequired[int]
    pg_template_edit: NotRequired[int]
    pg_template_delete: NotRequired[int]
    pg_personalization_add: NotRequired[int]
    pg_personalization_edit: NotRequired[int]
    pg_personalization_delete: NotRequired[int]
    pg_automation_manage: NotRequired[int]
    pg_form_edit: NotRequired[int]
    pg_reports_campaign: NotRequired[int]
    pg_reports_list: NotRequired[int]
    pg_reports_user: NotRequired[int]
    pg_reports_trend: NotRequired[int]
    pg_startup_reports: NotRequired[int]
    pg_startup_gettingstarted: NotRequired[int]
    pg_deal: NotRequired[int]
    pg_deal_delete: NotRequired[int]
    pg_deal_reassign: NotRequired[int]
    pg_deal_group_add: NotRequired[int]
    pg_deal_group_edit: NotRequired[int]
    pg_deal_group_delete: NotRequired[int]
    pg_saved_responses_manage: NotRequired[int]
    sdate: NotRequired[str]
    req_approval: NotRequired[int]
    req_approval1st: NotRequired[int]
    req_approval_notify: NotRequired[str]
    socialdata: NotRequired[str]
    links: NotRequired[LinksGroupDict]
    id: NotRequired[str]
