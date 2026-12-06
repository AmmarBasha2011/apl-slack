"""مولّد تلقائياً — مكتبة slack لـ APL.

مكتبة slack للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية slack، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SLACK_FUNCS = {
    "سلاك_بارامتير_ميسينج_خطأ": "slack.ParamterMissingError",
    "سلاك_كومبونينت_نوت_ريجيستيريد_خطأ": "slack.ComponentNotRegisteredError",
    "سلاك_كونتينير": "slack.Container",
    "سلاك_كونتينير_ابلي": "slack.Container.apply",
    "سلاك_كونتينير_اكسيسيد": "slack.Container.accessed",
    "سلاك_كونتينير_بروفيد": "slack.Container.provide",
    "سلاك_كونتينير_ريجيستير": "slack.Container.register",
    "سلاك_كونتينير_ريسيت": "slack.Container.reset",
    "سلاك_كونتينير_ينجيكت": "slack.Container.inject",
    "سلاك_ينفوك": "slack.invoke",
}

SLACK_CONSTS = {
}

IMPORT_MODULES = ['slack']
IMPORT_CHECK = r"(?<![\w.])(?:slack)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SLACK_HELP = [
    "# slack - مكتبة slack للغة APL",
]

_SLACK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _slack_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SLACK_CONSTS:
        return SLACK_CONSTS[word]
    if word in SLACK_FUNCS:
        return SLACK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SLACK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SLACK_TOKEN.sub(_slack_replace, text)
