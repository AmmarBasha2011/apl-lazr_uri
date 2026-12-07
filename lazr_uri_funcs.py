"""مولّد تلقائياً — مكتبة lazr_uri لـ APL.

مكتبة lazr_uri للغة APL.

الأسماء مأخوذة من سطح الحزمة العام lazr.uri: كل اسم عام بيترجم لمسار Python كامل
وبيشير لكائن حقيقي في الحزمة، حتى لو كان معرّف في موديول داخلي.
"""

import re

LAZR_URI_FUNCS = {
    "لازر_يوري_ينفاليد_URI_خطأ": "lazr.uri.InvalidURIError",
    "لازر_يوري_URI": "lazr.uri.URI",
    "لازر_يوري_جد_وريس_ين_نص": "lazr.uri.find_uris_in_text",
    "لازر_يوري_ميرج": "lazr.uri.merge",
    "لازر_يوري_احذف_دوت_سيجمينتس": "lazr.uri.remove_dot_segments",
}

LAZR_URI_CONSTS = {
    "لازر_يوري_بوسيبل_وري_ري": "lazr.uri.possible_uri_re",
}

IMPORT_MODULES = ['lazr.uri']
IMPORT_CHECK = r"(?<![\w.])(?:lazr.uri)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAZR_URI_HELP = [
    "# lazr_uri - مكتبة lazr_uri للغة APL",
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
