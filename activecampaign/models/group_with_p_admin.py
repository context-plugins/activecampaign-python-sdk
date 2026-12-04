from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_group import LinksGroup, LinksGroupDict


class GroupWithPAdmin(SdkBaseModel):
    title: Optional[str] = UNSET
    descript: Optional[str] = UNSET
    unsubscribelink: Optional[str] = UNSET
    optinconfirm: Optional[str] = UNSET
    p_admin: Optional[str] = UNSET
    pg_list_add: Optional[str] = Field(default=UNSET, alias="pgListAdd")
    pg_list_edit: Optional[str] = Field(default=UNSET, alias="pgListEdit")
    pg_list_delete: Optional[str] = Field(default=UNSET, alias="pgListDelete")
    pg_list_headers: Optional[str] = Field(default=UNSET, alias="pgListHeaders")
    pg_list_emailaccount: Optional[str] = Field(default=UNSET, alias="pgListEmailaccount")
    pg_list_bounce: Optional[str] = Field(default=UNSET, alias="pgListBounce")
    pg_message_add: Optional[str] = Field(default=UNSET, alias="pgMessageAdd")
    pg_message_edit: Optional[str] = Field(default=UNSET, alias="pgMessageEdit")
    pg_message_delete: Optional[str] = Field(default=UNSET, alias="pgMessageDelete")
    pg_message_send: Optional[str] = Field(default=UNSET, alias="pgMessageSend")
    pg_contact_add: Optional[str] = Field(default=UNSET, alias="pgContactAdd")
    pg_contact_edit: Optional[str] = Field(default=UNSET, alias="pgContactEdit")
    pg_contact_delete: Optional[str] = Field(default=UNSET, alias="pgContactDelete")
    pg_contact_merge: Optional[str] = Field(default=UNSET, alias="pgContactMerge")
    pg_contact_import: Optional[str] = Field(default=UNSET, alias="pgContactImport")
    pg_contact_approve: Optional[str] = Field(default=UNSET, alias="pgContactApprove")
    pg_contact_export: Optional[str] = Field(default=UNSET, alias="pgContactExport")
    pg_contact_sync: Optional[str] = Field(default=UNSET, alias="pgContactSync")
    pg_contact_filters: Optional[str] = Field(default=UNSET, alias="pgContactFilters")
    pg_contact_actions: Optional[str] = Field(default=UNSET, alias="pgContactActions")
    pg_contact_fields: Optional[str] = Field(default=UNSET, alias="pgContactFields")
    pg_user_add: Optional[str] = UNSET
    pg_user_edit: Optional[str] = UNSET
    pg_user_delete: Optional[str] = UNSET
    pg_group_add: Optional[str] = Field(default=UNSET, alias="pgGroupAdd")
    pg_group_edit: Optional[str] = Field(default=UNSET, alias="pgGroupEdit")
    pg_group_delete: Optional[str] = Field(default=UNSET, alias="pgGroupDelete")
    pg_template_add: Optional[str] = Field(default=UNSET, alias="pgTemplateAdd")
    pg_template_edit: Optional[str] = Field(default=UNSET, alias="pgTemplateEdit")
    pg_template_delete: Optional[str] = Field(default=UNSET, alias="pgTemplateDelete")
    pg_personalization_add: Optional[str] = Field(default=UNSET, alias="pgPersonalizationAdd")
    pg_personalization_edit: Optional[str] = Field(default=UNSET, alias="pgPersonalizationEdit")
    pg_personalization_delete: Optional[str] = Field(default=UNSET, alias="pgPersonalizationDelete")
    pg_automation_manage: Optional[str] = Field(default=UNSET, alias="pgAutomationManage")
    pg_form_edit: Optional[str] = Field(default=UNSET, alias="pgFormEdit")
    pg_reports_campaign: Optional[str] = Field(default=UNSET, alias="pgReportsCampaign")
    pg_reports_list: Optional[str] = Field(default=UNSET, alias="pgReportsList")
    pg_reports_user: Optional[str] = Field(default=UNSET, alias="pgReportsUser")
    pg_reports_trend: Optional[str] = Field(default=UNSET, alias="pgReportsTrend")
    pg_startup_reports: Optional[str] = Field(default=UNSET, alias="pgStartupReports")
    pg_startup_gettingstarted: Optional[str] = Field(default=UNSET, alias="pgStartupGettingstarted")
    pg_deal: Optional[str] = Field(default=UNSET, alias="pgDeal")
    pg_deal_delete: Optional[str] = Field(default=UNSET, alias="pgDealDelete")
    pg_deal_reassign: Optional[str] = Field(default=UNSET, alias="pgDealReassign")
    pg_deal_group_add: Optional[str] = Field(default=UNSET, alias="pgDealGroupAdd")
    pg_deal_group_edit: Optional[str] = Field(default=UNSET, alias="pgDealGroupEdit")
    pg_deal_group_delete: Optional[str] = Field(default=UNSET, alias="pgDealGroupDelete")
    pg_saved_responses_manage: Optional[str] = Field(default=UNSET, alias="pgSavedResponsesManage")
    sdate: Optional[str] = UNSET
    req_approval: Optional[str] = Field(default=UNSET, alias="reqApproval")
    req_approval1st: Optional[str] = Field(default=UNSET, alias="reqApproval1st")
    req_approval_notify: Optional[str] = Field(default=UNSET, alias="reqApprovalNotify")
    socialdata: Optional[str] = UNSET
    links: Optional[LinksGroup] = UNSET
    id: Optional[str] = UNSET


class GroupWithPAdminDict(TypedDict):
    title: NotRequired[str]
    descript: NotRequired[str]
    unsubscribelink: NotRequired[str]
    optinconfirm: NotRequired[str]
    p_admin: NotRequired[str]
    pg_list_add: NotRequired[str]
    pg_list_edit: NotRequired[str]
    pg_list_delete: NotRequired[str]
    pg_list_headers: NotRequired[str]
    pg_list_emailaccount: NotRequired[str]
    pg_list_bounce: NotRequired[str]
    pg_message_add: NotRequired[str]
    pg_message_edit: NotRequired[str]
    pg_message_delete: NotRequired[str]
    pg_message_send: NotRequired[str]
    pg_contact_add: NotRequired[str]
    pg_contact_edit: NotRequired[str]
    pg_contact_delete: NotRequired[str]
    pg_contact_merge: NotRequired[str]
    pg_contact_import: NotRequired[str]
    pg_contact_approve: NotRequired[str]
    pg_contact_export: NotRequired[str]
    pg_contact_sync: NotRequired[str]
    pg_contact_filters: NotRequired[str]
    pg_contact_actions: NotRequired[str]
    pg_contact_fields: NotRequired[str]
    pg_user_add: NotRequired[str]
    pg_user_edit: NotRequired[str]
    pg_user_delete: NotRequired[str]
    pg_group_add: NotRequired[str]
    pg_group_edit: NotRequired[str]
    pg_group_delete: NotRequired[str]
    pg_template_add: NotRequired[str]
    pg_template_edit: NotRequired[str]
    pg_template_delete: NotRequired[str]
    pg_personalization_add: NotRequired[str]
    pg_personalization_edit: NotRequired[str]
    pg_personalization_delete: NotRequired[str]
    pg_automation_manage: NotRequired[str]
    pg_form_edit: NotRequired[str]
    pg_reports_campaign: NotRequired[str]
    pg_reports_list: NotRequired[str]
    pg_reports_user: NotRequired[str]
    pg_reports_trend: NotRequired[str]
    pg_startup_reports: NotRequired[str]
    pg_startup_gettingstarted: NotRequired[str]
    pg_deal: NotRequired[str]
    pg_deal_delete: NotRequired[str]
    pg_deal_reassign: NotRequired[str]
    pg_deal_group_add: NotRequired[str]
    pg_deal_group_edit: NotRequired[str]
    pg_deal_group_delete: NotRequired[str]
    pg_saved_responses_manage: NotRequired[str]
    sdate: NotRequired[str]
    req_approval: NotRequired[str]
    req_approval1st: NotRequired[str]
    req_approval_notify: NotRequired[str]
    socialdata: NotRequired[str]
    links: NotRequired[LinksGroupDict]
    id: NotRequired[str]
