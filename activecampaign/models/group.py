from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Group(SdkBaseModel):
    title: str
    """Title of the group to be created"""

    descript: Optional[str] = UNSET
    """Group description"""

    pg_message_add: bool = Field(default=False, alias="pgMessageAdd")
    """Permission for adding messages"""

    unsubscribelink: bool = False
    """Whether or not to force unsubscribe links"""

    optinconfirm: bool = False
    """Whether or not to force optin confirm for this group"""

    pg_list_add: bool = Field(default=False, alias="pgListAdd")
    """Permission for adding lists"""

    pg_list_edit: bool = Field(default=False, alias="pgListEdit")
    """Permission for editing lists"""

    pg_list_delete: bool = Field(default=False, alias="pgListDelete")
    """Permission for deleting lists"""

    pg_list_headers: bool = Field(default=False, alias="pgListHeaders")
    """Permission for managing custom email headers"""

    pg_list_emailaccount: bool = Field(default=False, alias="pgListEmailaccount")
    """Permission for managing Unsubscribe By Email"""

    pg_list_bounce: bool = Field(default=False, alias="pgListBounce")
    """Permission for accessing list bounce settings"""

    pg_message_edit: bool = Field(default=False, alias="pgMessageEdit")
    """Permission for editing messages"""

    pg_message_delete: bool = Field(default=False, alias="pgMessageDelete")
    """Permission for deleting messages"""

    pg_message_send: bool = Field(default=False, alias="pgMessageSend")
    """Permission for sending messages"""

    pg_contact_add: bool = Field(default=False, alias="pgContactAdd")
    """Permission for adding contacts"""

    pg_contact_edit: bool = Field(default=False, alias="pgContactEdit")
    """Permission for editing contacts"""

    pg_contact_delete: bool = Field(default=False, alias="pgContactDelete")
    """Permission for deleting contacts"""

    pg_contact_merge: bool = Field(default=False, alias="pgContactMerge")
    """Permission for merging contacts"""

    pg_contact_import: bool = Field(default=False, alias="pgContactImport")
    """Permission for importing contacts"""

    pg_contact_approve: bool = Field(default=False, alias="pgContactApprove")
    """Permission for approving contacts"""

    pg_contact_export: bool = Field(default=False, alias="pgContactExport")
    """Permission for exporting contacts"""

    pg_contact_sync: bool = Field(default=False, alias="pgContactSync")
    """Permission for syncing contacts"""

    pg_contact_filters: bool = Field(default=False, alias="pgContactFilters")
    """Permission for managing contact list segments"""

    pg_contact_actions: bool = Field(default=False, alias="pgContactActions")
    """Permission for managing contact actions"""

    pg_contact_fields: bool = Field(default=False, alias="pgContactFields")
    """Permission for managing contact custom fields"""

    pg_user_add: bool = False
    """Permission for adding users"""

    pg_user_edit: bool = False
    """Permission for editing users"""

    pg_user_delete: bool = False
    """Permission for deleting users"""

    pg_group_add: bool = Field(default=False, alias="pgGroupAdd")
    """Permission for adding groups"""

    pg_group_edit: bool = Field(default=False, alias="pgGroupEdit")
    """Permission for editing groups"""

    pg_group_delete: bool = Field(default=False, alias="pgGroupDelete")
    """Permission for deleting groups"""

    pg_template_add: bool = Field(default=False, alias="pgTemplateAdd")
    """Permission for adding templates"""

    pg_template_edit: bool = Field(default=False, alias="pgTemplateEdit")
    """Permission for editing templates"""

    pg_template_delete: bool = Field(default=False, alias="pgTemplateDelete")
    """Permission for deleting templates"""

    pg_personalization_add: bool = Field(default=False, alias="pgPersonalizationAdd")
    """Permission for adding personalization tags"""

    pg_personalization_edit: bool = Field(default=False, alias="pgPersonalizationEdit")
    """Permission for editing personalization tags"""

    pg_personalization_delete: bool = Field(default=False, alias="pgPersonalizationDelete")
    """Permission for deleting personalization tags"""

    pg_automation_manage: bool = Field(default=False, alias="pgAutomationManage")
    pg_form_edit: bool = Field(default=False, alias="pgFormEdit")
    """Permission for editing subscription forms"""

    pg_reports_campaign: bool = Field(default=False, alias="pgReportsCampaign")
    """Permission for viewing campaign reports"""

    pg_reports_list: bool = Field(default=False, alias="pgReportsList")
    """Permission for viewing list reports"""

    pg_reports_user: bool = Field(default=False, alias="pgReportsUser")
    """Permission for viewing user reports"""

    pg_startup_reports: bool = Field(default=False, alias="pgStartupReports")
    """Campaign ID of last campaign report viewed to decide whether to show link on startup"""

    pg_reports_trend: bool = Field(default=False, alias="pgReportsTrend")
    """Permission for viewing trend reports"""

    pg_startup_gettingstarted: bool = Field(default=False, alias="pgStartupGettingstarted")
    """Whether or not to show the "getting started" tutorial on overview page"""

    pg_deal: bool = Field(default=False, alias="pgDeal")
    """Permission for viewing deals"""

    pg_deal_delete: bool = Field(default=False, alias="pgDealDelete")
    """Permission for deleting deals"""

    pg_deal_reassign: bool = Field(default=False, alias="pgDealReassign")
    """Permission for reassigning deals"""

    pg_deal_group_add: bool = Field(default=False, alias="pgDealGroupAdd")
    """Permission for adding deal groups"""

    pg_deal_group_edit: bool = Field(default=False, alias="pgDealGroupEdit")
    """Permission for editing deal groups"""

    pg_deal_group_delete: bool = Field(default=False, alias="pgDealGroupDelete")
    """Permission for deleting deals groups"""

    pg_saved_responses_manage: bool = Field(default=False, alias="pgSavedResponsesManage")
    """Permission for managing saved responses"""

    pg_tag_manage: bool = Field(default=False, alias="pgTagManage")
    """Permission for managing tags"""

    req_approval: bool = Field(default=False, alias="reqApproval")
    """Whether or not this group requires all campaigns to be approved"""

    req_approval1st: bool = Field(default=False, alias="reqApproval1st")
    """Whether or not this group requires first campaign to be approved"""

    req_approval_notify: Optional[str] = Field(default=UNSET, alias="reqApprovalNotify")
    """Who to notify for approval related issues (email)"""

    socialdata: bool = False
    """Whether or not to show social links in campaigns sent from this group"""


class GroupDict(TypedDict):
    title: str
    descript: NotRequired[str]
    pg_message_add: NotRequired[bool]
    unsubscribelink: NotRequired[bool]
    optinconfirm: NotRequired[bool]
    pg_list_add: NotRequired[bool]
    pg_list_edit: NotRequired[bool]
    pg_list_delete: NotRequired[bool]
    pg_list_headers: NotRequired[bool]
    pg_list_emailaccount: NotRequired[bool]
    pg_list_bounce: NotRequired[bool]
    pg_message_edit: NotRequired[bool]
    pg_message_delete: NotRequired[bool]
    pg_message_send: NotRequired[bool]
    pg_contact_add: NotRequired[bool]
    pg_contact_edit: NotRequired[bool]
    pg_contact_delete: NotRequired[bool]
    pg_contact_merge: NotRequired[bool]
    pg_contact_import: NotRequired[bool]
    pg_contact_approve: NotRequired[bool]
    pg_contact_export: NotRequired[bool]
    pg_contact_sync: NotRequired[bool]
    pg_contact_filters: NotRequired[bool]
    pg_contact_actions: NotRequired[bool]
    pg_contact_fields: NotRequired[bool]
    pg_user_add: NotRequired[bool]
    pg_user_edit: NotRequired[bool]
    pg_user_delete: NotRequired[bool]
    pg_group_add: NotRequired[bool]
    pg_group_edit: NotRequired[bool]
    pg_group_delete: NotRequired[bool]
    pg_template_add: NotRequired[bool]
    pg_template_edit: NotRequired[bool]
    pg_template_delete: NotRequired[bool]
    pg_personalization_add: NotRequired[bool]
    pg_personalization_edit: NotRequired[bool]
    pg_personalization_delete: NotRequired[bool]
    pg_automation_manage: NotRequired[bool]
    pg_form_edit: NotRequired[bool]
    pg_reports_campaign: NotRequired[bool]
    pg_reports_list: NotRequired[bool]
    pg_reports_user: NotRequired[bool]
    pg_startup_reports: NotRequired[bool]
    pg_reports_trend: NotRequired[bool]
    pg_startup_gettingstarted: NotRequired[bool]
    pg_deal: NotRequired[bool]
    pg_deal_delete: NotRequired[bool]
    pg_deal_reassign: NotRequired[bool]
    pg_deal_group_add: NotRequired[bool]
    pg_deal_group_edit: NotRequired[bool]
    pg_deal_group_delete: NotRequired[bool]
    pg_saved_responses_manage: NotRequired[bool]
    pg_tag_manage: NotRequired[bool]
    req_approval: NotRequired[bool]
    req_approval1st: NotRequired[bool]
    req_approval_notify: NotRequired[str]
    socialdata: NotRequired[bool]
