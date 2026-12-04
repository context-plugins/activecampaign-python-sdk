from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LanguageEnum(str, Enum):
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

    AF = "af"
    SQ = "sq"
    AR = "ar"
    AZ = "az"
    BN = "bn"
    BG = "bg"
    CA = "ca"
    ZH_CN = "zh_CN"
    ZH_HK = "zh_HK"
    ZH_TW = "zh_TW"
    HR = "hr"
    CS = "cs"
    DA = "da"
    NL = "nl"
    EN = "en"
    EN_GB = "en_GB"
    EN_US = "en_US"
    ET = "et"
    FIL = "fil"
    FI = "fi"
    FR = "fr"
    KA = "ka"
    DE = "de"
    EL = "el"
    GU = "gu"
    HA = "ha"
    HE = "he"
    HI = "hi"
    HU = "hu"
    ID = "id"
    GA = "ga"
    IT = "it"
    JA = "ja"
    KN = "kn"
    KK = "kk"
    RW_RW = "rw_RW"
    KO = "ko"
    KY_KG = "ky_KG"
    LO = "lo"
    LV = "lv"
    LT = "lt"
    MK = "mk"
    MS = "ms"
    ML = "ml"
    MR = "mr"
    NB = "nb"
    FA = "fa"
    PL = "pl"
    PT_BR = "pt_BR"
    PT_PT = "pt_PT"
    PA = "pa"
    RO = "ro"
    RU = "ru"
    SR = "sr"
    SK = "sk"
    SL = "sl"
    ES = "es"
    ES_AR = "es_AR"
    ES_ES = "es_ES"
    ES_MX = "es_MX"
    SW = "sw"
    SV = "sv"
    TA = "ta"
    TE = "te"
    TH = "th"
    TR = "tr"
    UK = "uk"
    UR = "ur"
    UZ = "uz"
    VI = "vi"
    ZU = "zu"

    __str__ = str.__str__


LanguageEnumOrStr: TypeAlias = Annotated[LanguageEnum | str, open_enum_validator(LanguageEnum)]
