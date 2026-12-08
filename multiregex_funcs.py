"""مولّد تلقائياً — مكتبة multiregex لـ APL.

مكتبة multiregex للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية multiregex، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MULTIREGEX_FUNCS = {
    "مولتيريجيكس_اهوكوراسيك_خطأ": "multiregex.AhocorasickError",
    "مولتيريجيكس_جينيرات_بريماتشيرس": "multiregex.generate_prematchers",
    "مولتيريجيكس_ريجيكس_ماتشير": "multiregex.RegexMatcher",
    "مولتيريجيكس_ريجيكس_ماتشير_جلب_باتيرن_كانديداتيس": "multiregex.RegexMatcher.get_pattern_candidates",
    "مولتيريجيكس_ريجيكس_ماتشير_جلب_بريماتشير_خطأ_بوسيتيفيس": "multiregex.RegexMatcher.get_prematcher_false_positives",
    "مولتيريجيكس_ريجيكس_ماتشير_جينيرات_بريماتشيرس": "multiregex.RegexMatcher.generate_prematchers",
    "مولتيريجيكس_ريجيكس_ماتشير_سيرتش": "multiregex.RegexMatcher.search",
    "مولتيريجيكس_ريجيكس_ماتشير_شغّل": "multiregex.RegexMatcher.run",
    "مولتيريجيكس_ريجيكس_ماتشير_طابق": "multiregex.RegexMatcher.match",
    "مولتيريجيكس_ريجيكس_ماتشير_فورمات_بريماتشير_خطأ_بوسيتيفيس": "multiregex.RegexMatcher.format_prematcher_false_positives",
    "مولتيريجيكس_ريجيكس_ماتشير_فولماتش": "multiregex.RegexMatcher.fullmatch",
    "مولتيريجيكس_فاليدات_بريماتشير": "multiregex.validate_prematcher",
}

MULTIREGEX_CONSTS = {
}

IMPORT_MODULES = ['multiregex']
IMPORT_CHECK = r"(?<![\w.])(?:multiregex)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MULTIREGEX_HELP = [
    "# multiregex - مكتبة multiregex للغة APL",
]

_MULTIREGEX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _multiregex_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MULTIREGEX_CONSTS:
        return MULTIREGEX_CONSTS[word]
    if word in MULTIREGEX_FUNCS:
        return MULTIREGEX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MULTIREGEX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MULTIREGEX_TOKEN.sub(_multiregex_replace, text)
