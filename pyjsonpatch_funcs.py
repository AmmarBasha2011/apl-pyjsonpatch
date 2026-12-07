"""مولّد تلقائياً — مكتبة pyjsonpatch لـ APL.

مكتبة pyjsonpatch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyjsonpatch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYJSONPATCH_FUNCS = {
    "بيجسونباتش_أنواع_أضف_وبيراتيون": "pyjsonpatch.types.AddOperation",
    "بيجسونباتش_أنواع_ابلي_نتيجة": "pyjsonpatch.types.ApplyResult",
    "بيجسونباتش_أنواع_احذف_وبيراتيون": "pyjsonpatch.types.RemoveOperation",
    "بيجسونباتش_أنواع_انسخ_وبيراتيون": "pyjsonpatch.types.CopyOperation",
    "بيجسونباتش_أنواع_تيست_وبيراتيون": "pyjsonpatch.types.TestOperation",
    "بيجسونباتش_أنواع_ريبلاك_وبيراتيون": "pyjsonpatch.types.ReplaceOperation",
    "بيجسونباتش_أنواع_موف_وبيراتيون": "pyjsonpatch.types.MoveOperation",
    "بيجسونباتش_ابلي_ابلي_باتش": "pyjsonpatch.apply.apply_patch",
    "بيجسونباتش_ابلي_ابلي_وبيراتيون": "pyjsonpatch.apply.apply_operation",
    "بيجسونباتش_ابلي_جلب_حسب_بوينتير": "pyjsonpatch.apply.get_by_pointer",
    "بيجسونباتش_جينيرات_جينيرات_باتش": "pyjsonpatch.generate.generate_patch",
    "بيجسونباتش_وتيلس_ونيسكاب_جسون_بتر": "pyjsonpatch.utils.unescape_json_ptr",
    "بيجسونباتش_وتيلس_يسكاب_جسون_بتر": "pyjsonpatch.utils.escape_json_ptr",
}

PYJSONPATCH_CONSTS = {
}

IMPORT_MODULES = ['pyjsonpatch', 'pyjsonpatch.apply', 'pyjsonpatch.generate', 'pyjsonpatch.types', 'pyjsonpatch.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyjsonpatch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYJSONPATCH_HELP = [
    "# pyjsonpatch - مكتبة pyjsonpatch للغة APL",
]

_PYJSONPATCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyjsonpatch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYJSONPATCH_CONSTS:
        return PYJSONPATCH_CONSTS[word]
    if word in PYJSONPATCH_FUNCS:
        return PYJSONPATCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYJSONPATCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYJSONPATCH_TOKEN.sub(_pyjsonpatch_replace, text)
