from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrdersMatchPhrase(str, Enum):
    DESC = "'DESC'"
    ASC = "'ASC'"

    __str__ = str.__str__


OrdersMatchPhraseOrStr: TypeAlias = Annotated[OrdersMatchPhrase | str, open_enum_validator(OrdersMatchPhrase)]
