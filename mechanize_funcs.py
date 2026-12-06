"""مولّد تلقائياً — مكتبة mechanize لـ APL.

مكتبة mechanize للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mechanize، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MECHANIZE_FUNCS = {
    "ميتشانيز_بوليجلوت_إنشاء_ريسبونس_معلومات": "mechanize.polyglot.create_response_info",
    "ميتشانيز_بوليجلوت_اس_ونيكود": "mechanize.polyglot.as_unicode",
    "ميتشانيز_بوليجلوت_جيتيتيم": "mechanize.polyglot.getitem",
    "ميتشانيز_بوليجلوت_جيثيديرس": "mechanize.polyglot.getheaders",
    "ميتشانيز_بوليجلوت_ريس_ويث_تراسيباك": "mechanize.polyglot.raise_with_traceback",
    "ميتشانيز_بوليجلوت_سبليتاتر": "mechanize.polyglot.splitattr",
    "ميتشانيز_بوليجلوت_سبليتباسود": "mechanize.polyglot.splitpasswd",
    "ميتشانيز_بوليجلوت_سبليتبورت": "mechanize.polyglot.splitport",
    "ميتشانيز_بوليجلوت_سبليتفالوي": "mechanize.polyglot.splitvalue",
    "ميتشانيز_بوليجلوت_سبليتوسير": "mechanize.polyglot.splituser",
    "ميتشانيز_بوليجلوت_سبليتيب": "mechanize.polyglot.splittype",
    "ميتشانيز_بوليجلوت_هل_كلاس": "mechanize.polyglot.is_class",
    "ميتشانيز_بوليجلوت_هل_مابينج": "mechanize.polyglot.is_mapping",
    "ميتشانيز_بوليجلوت_هل_نص": "mechanize.polyglot.is_string",
    "ميتشانيز_بوليجلوت_ورلوبين": "mechanize.polyglot.urlopen",
    "ميتشانيز_بوليجلوت_ورليب_سبليثوست": "mechanize.polyglot.urllib_splithost",
    "ميتشانيز_بوليجلوت_يتيرفالويس": "mechanize.polyglot.itervalues",
    "ميتشانيز_بوليجلوت_يتيريتيمس": "mechanize.polyglot.iteritems",
}

MECHANIZE_CONSTS = {
    "ميتشانيز_USE_BARE_يكسيبت": "mechanize.USE_BARE_EXCEPT",
    "ميتشانيز_بوليجلوت_افتراضي_HTTP_PORT": "mechanize.polyglot.DEFAULT_HTTP_PORT",
}

IMPORT_MODULES = ['mechanize', 'mechanize.polyglot']
IMPORT_CHECK = r"(?<![\w.])(?:mechanize)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MECHANIZE_HELP = [
    "# mechanize - مكتبة mechanize للغة APL",
]

_MECHANIZE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mechanize_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MECHANIZE_CONSTS:
        return MECHANIZE_CONSTS[word]
    if word in MECHANIZE_FUNCS:
        return MECHANIZE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MECHANIZE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MECHANIZE_TOKEN.sub(_mechanize_replace, text)
