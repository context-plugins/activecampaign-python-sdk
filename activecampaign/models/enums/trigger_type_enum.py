from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TriggerTypeEnum(str, Enum):
    """* ``INBOUND_ANY_MESSAGE`` - Inbound Any Message
    * ``INBOUND_SPECIFIC_MESSAGE`` - Inbound Specific Message
    * ``OUTBOUND_CAMPAIGN_API`` - Outbound Campaign Api
    * ``OUTBOUND_CAMPAIGN_CSV`` - Outbound Campaign Csv
    * ``OUTBOUND_CAMPAIGN_SEGMENT`` - Outbound Campaign Segment
    * ``OUTBOUND_ANY`` - Outbound Any
    * ``META_C2WA`` - Meta C2Wa
    * ``INTEGRATIONS_HUBSPOT`` - Integrations Hubspot
    * ``INTEGRATIONS_ZAPIER`` - Integrations Zapier
    * ``FROM_FLOW`` - From Flow
    * ``CSAT`` - Csat
    * ``OTHER`` - Other"""

    INBOUND_ANY_MESSAGE = "INBOUND_ANY_MESSAGE"
    INBOUND_SPECIFIC_MESSAGE = "INBOUND_SPECIFIC_MESSAGE"
    OUTBOUND_CAMPAIGN_API = "OUTBOUND_CAMPAIGN_API"
    OUTBOUND_CAMPAIGN_CSV = "OUTBOUND_CAMPAIGN_CSV"
    OUTBOUND_CAMPAIGN_SEGMENT = "OUTBOUND_CAMPAIGN_SEGMENT"
    OUTBOUND_ANY = "OUTBOUND_ANY"
    META_C2_WA = "META_C2WA"
    INTEGRATIONS_HUBSPOT = "INTEGRATIONS_HUBSPOT"
    INTEGRATIONS_ZAPIER = "INTEGRATIONS_ZAPIER"
    FROM_FLOW = "FROM_FLOW"
    CSAT = "CSAT"
    OTHER = "OTHER"

    __str__ = str.__str__


TriggerTypeEnumOrStr: TypeAlias = Annotated[TriggerTypeEnum | str, open_enum_validator(TriggerTypeEnum)]
