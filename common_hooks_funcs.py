"""مولّد تلقائياً — مكتبة common_hooks لـ APL.

مكتبة common_hooks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية common_hooks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COMMON_HOOKS_FUNCS = {
    "كومون_هوكس_كور_كور_هوك": "common_hooks.core.CoreHook",
    "كومون_هوكس_كور_كور_هوك_اتاتش": "common_hooks.core.CoreHook.attach",
    "كومون_هوكس_كور_كور_هوك_جلب_اسينك_هوكس": "common_hooks.core.CoreHook.get_async_hooks",
    "كومون_هوكس_كور_كور_هوك_جلب_تزامن_هوكس": "common_hooks.core.CoreHook.get_sync_hooks",
    "كومون_هوكس_كور_كور_هوك_ينستال": "common_hooks.core.CoreHook.install",
    "كومون_هوكس_كونديتيونس_شرط_شرط": "common_hooks.conditions.condition.Condition",
    "كومون_هوكس_كونديتيونس_شرط_شرط_مطابقات": "common_hooks.conditions.condition.Condition.matches",
    "كومون_هوكس_كونديتيونس_هتب_شرط_هتب_ريكويست_شرط": "common_hooks.conditions.http_condition.HttpRequestCondition",
    "كومون_هوكس_كونديتيونس_هتب_شرط_هتب_ريكويست_شرط_مطابقات": "common_hooks.conditions.http_condition.HttpRequestCondition.matches",
}

COMMON_HOOKS_CONSTS = {
    "كومون_هوكس_كور_TYPE_تشيكينج": "common_hooks.core.TYPE_CHECKING",
}

IMPORT_MODULES = ['common_hooks', 'common_hooks.conditions.condition', 'common_hooks.conditions.http_condition', 'common_hooks.core', 'common_hooks.fastapi.hook', 'common_hooks.httpx.hook']
IMPORT_CHECK = r"(?<![\w.])(?:common_hooks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COMMON_HOOKS_HELP = [
    "# common_hooks - مكتبة common_hooks للغة APL",
]

_COMMON_HOOKS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _common_hooks_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COMMON_HOOKS_CONSTS:
        return COMMON_HOOKS_CONSTS[word]
    if word in COMMON_HOOKS_FUNCS:
        return COMMON_HOOKS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COMMON_HOOKS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COMMON_HOOKS_TOKEN.sub(_common_hooks_replace, text)
