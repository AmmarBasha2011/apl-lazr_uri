"""مولّد تلقائياً — مكتبة lazr_uri لـ APL.

مكتبة lazr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lazr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAZR_URI_FUNCS = {
    "لازر_إعداد_ينتيرفاسيس_إعداد_ستشيما_خطأ": "lazr.config.interfaces.ConfigSchemaError",
    "لازر_إعداد_ينتيرفاسيس_إعداد_يرورس": "lazr.config.interfaces.ConfigErrors",
    "لازر_إعداد_ينتيرفاسيس_ريديفينيد_سيكتيون_خطأ": "lazr.config.interfaces.RedefinedSectionError",
    "لازر_إعداد_ينتيرفاسيس_ريديفينيد_مفتاح_خطأ": "lazr.config.interfaces.RedefinedKeyError",
    "لازر_إعداد_ينتيرفاسيس_نو_إعداد_خطأ": "lazr.config.interfaces.NoConfigError",
    "لازر_إعداد_ينتيرفاسيس_نو_كاتيجوري_خطأ": "lazr.config.interfaces.NoCategoryError",
    "لازر_إعداد_ينتيرفاسيس_ونكنون_سيكتيون_خطأ": "lazr.config.interfaces.UnknownSectionError",
    "لازر_إعداد_ينتيرفاسيس_ونكنون_مفتاح_خطأ": "lazr.config.interfaces.UnknownKeyError",
    "لازر_إعداد_ينتيرفاسيس_ينفاليد_سيكتيون_اسم_خطأ": "lazr.config.interfaces.InvalidSectionNameError",
}

LAZR_URI_CONSTS = {
}

IMPORT_MODULES = ['lazr', 'lazr.config.interfaces']
IMPORT_CHECK = r"(?<![\w.])(?:lazr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAZR_URI_HELP = [
    "# lazr_uri - مكتبة lazr للغة APL",
]

_LAZR_URI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lazr_uri_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAZR_URI_CONSTS:
        return LAZR_URI_CONSTS[word]
    if word in LAZR_URI_FUNCS:
        return LAZR_URI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAZR_URI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAZR_URI_TOKEN.sub(_lazr_uri_replace, text)
