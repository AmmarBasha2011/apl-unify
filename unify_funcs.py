"""مولّد تلقائياً — مكتبة unify لـ APL.

مكتبة unify للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unify، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNIFY_FUNCS = {
    "ونيفي_افتح_ويث_ينكودينج": "unify.open_with_encoding",
    "ونيفي_ديتيكت_ينكودينج": "unify.detect_encoding",
    "ونيفي_فورمات_كود": "unify.format_code",
    "ونيفي_فورمات_ملف": "unify.format_file",
    "ونيفي_مين": "unify.main",
    "ونيفي_ونيفي_كوتيس": "unify.unify_quotes",
}

UNIFY_CONSTS = {
}

IMPORT_MODULES = ['unify']
IMPORT_CHECK = r"(?<![\w.])(?:unify)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNIFY_HELP = [
    "# unify - مكتبة unify للغة APL",
]

_UNIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNIFY_CONSTS:
        return UNIFY_CONSTS[word]
    if word in UNIFY_FUNCS:
        return UNIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNIFY_TOKEN.sub(_unify_replace, text)
