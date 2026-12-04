from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.category_enum import CategoryEnumOrStr
from .enums.language_enum import LanguageEnumOrStr
from .enums.whats_app_template_status_enum import WhatsAppTemplateStatusEnumOrStr
from .simple_channel import SimpleChannel, SimpleChannelDict


class WhatsAppTemplateRead(SdkBaseModel):
    name: str
    language: LanguageEnumOrStr
    """* ``af`` - Afrikaans
    * ``sq`` - Albanian
    * ``ar`` - Arabic
    * ``az`` - Azerbaijani
    * ``bn`` - Bengali
    * ``bg`` - Bulgarian
    * ``ca`` - Catalan
    * ``zh_CN`` - Chinese (CHN)
    * ``zh_HK`` - Chinese (HKG)
    * ``zh_TW`` - Chinese (TAI)
    * ``hr`` - Croatian
    * ``cs`` - Czech
    * ``da`` - Danish
    * ``nl`` - Dutch
    * ``en`` - English
    * ``en_GB`` - English (UK)
    * ``en_US`` - English (US)
    * ``et`` - Estonian
    * ``fil`` - Filipino
    * ``fi`` - Finnish
    * ``fr`` - French
    * ``ka`` - Georgian
    * ``de`` - German
    * ``el`` - Greek
    * ``gu`` - Gujarati
    * ``ha`` - Hausa
    * ``he`` - Hebrew
    * ``hi`` - Hindi
    * ``hu`` - Hungarian
    * ``id`` - Indonesian
    * ``ga`` - Irish
    * ``it`` - Italian
    * ``ja`` - Japanese
    * ``kn`` - Kannada
    * ``kk`` - Kazakh
    * ``rw_RW`` - Kinyarwanda
    * ``ko`` - Korean
    * ``ky_KG`` - Kyrgyz (Kyrgyzstan)
    * ``lo`` - Lao
    * ``lv`` - Latvian
    * ``lt`` - Lithuanian
    * ``mk`` - Macedonian
    * ``ms`` - Malay
    * ``ml`` - Malayalam
    * ``mr`` - Marathi
    * ``nb`` - Norwegian
    * ``fa`` - Persian
    * ``pl`` - Polish
    * ``pt_BR`` - Portuguese (BR)
    * ``pt_PT`` - Portuguese (POR)
    * ``pa`` - Punjabi
    * ``ro`` - Romanian
    * ``ru`` - Russian
    * ``sr`` - Serbian
    * ``sk`` - Slovak
    * ``sl`` - Slovenian
    * ``es`` - Spanish
    * ``es_AR`` - Spanish (ARG)
    * ``es_ES`` - Spanish (SPA)
    * ``es_MX`` - Spanish (MEX)
    * ``sw`` - Swahili
    * ``sv`` - Swedish
    * ``ta`` - Tamil
    * ``te`` - Telugu
    * ``th`` - Thai
    * ``tr`` - Turkish
    * ``uk`` - Ukrainian
    * ``ur`` - Urdu
    * ``uz`` - Uzbek
    * ``vi`` - Vietnamese
    * ``zu`` - Zulu"""

    components: Optional[Any] = UNSET
    id: UUID
    """The UUID of the WhatsApp Template to be sent."""

    category: CategoryEnumOrStr
    """* ``ACCOUNT_UPDATE`` - Account Update
    * ``PAYMENT_UPDATE`` - Payment Update
    * ``PERSONAL_FINANCE_UPDATE`` - Personal Finance Update
    * ``SHIPPING_UPDATE`` - Shipping Update
    * ``RESERVATION_UPDATE`` - Reservation Update
    * ``ISSUE_RESOLUTION`` - Issue Resolution
    * ``APPOINTMENT_UPDATE`` - Appointment Update
    * ``TRANSPORTATION_UPDATE`` - Transportation Update
    * ``TICKET_UPDATE`` - Ticket Update
    * ``ALERT_UPDATE`` - Alert Update
    * ``AUTO_REPLY`` - Auto Reply
    * ``TRANSACTIONAL`` - Transactional
    * ``MARKETING`` - Marketing
    * ``OTP`` - Otp
    * ``AUTHENTICATION`` - Authentication
    * ``UTILITY`` - Utility"""

    status: Optional[WhatsAppTemplateStatusEnumOrStr] = UNSET
    """* ``draft`` - Draft
    * ``approved`` - Approved
    * ``in_appeal`` - In Appeal
    * ``pending`` - Pending
    * ``rejected`` - Rejected
    * ``pending_deletion`` - Pending Deletion
    * ``deleted`` - Deleted
    * ``disabled`` - Disabled
    * ``submitted`` - Submitted"""

    rejected_reason: OptionalNullable[str] = UNSET
    is_deleted: Optional[bool] = UNSET
    channel: SimpleChannel
    """The ID of the WhatsApp Channel that the WhatsApp Template is for."""

    is_sample: Optional[bool] = UNSET
    show_in_sandbox: Optional[bool] = UNSET


class WhatsAppTemplateReadDict(TypedDict):
    name: str
    language: LanguageEnumOrStr
    components: NotRequired[Any]
    id: UUID
    category: CategoryEnumOrStr
    status: NotRequired[WhatsAppTemplateStatusEnumOrStr]
    rejected_reason: NotRequired[str | None]
    is_deleted: NotRequired[bool]
    channel: SimpleChannelDict
    is_sample: NotRequired[bool]
    show_in_sandbox: NotRequired[bool]
