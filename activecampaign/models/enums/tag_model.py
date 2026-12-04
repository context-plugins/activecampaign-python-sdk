from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TagModel(str, Enum):
    SUPPORT_MATERIAL = "support_material"
    CAMPAIGN_MATERIAL = "campaign_material"
    BRAND_RULES = "brand_rules"
    BENCHMARK_DATA = "benchmark_data"
    PRODUCT_INFO = "product_info"

    __str__ = str.__str__


TagModelOrStr: TypeAlias = Annotated[TagModel | str, open_enum_validator(TagModel)]
