"""مولّد تلقائياً — مكتبة superjson لـ APL.

مكتبة superjson للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية superjson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUPERJSON_FUNCS = {
    "سوبيرجسون_بكج_اتوميكوريتيس_اتوميك_اكتب": "superjson.pkg.atomicwrites.atomic_write",
    "سوبيرجسون_بكج_اتوميكوريتيس_اتوميك_وريتير": "superjson.pkg.atomicwrites.AtomicWriter",
    "سوبيرجسون_بكج_اتوميكوريتيس_اتوميك_وريتير_افتح": "superjson.pkg.atomicwrites.AtomicWriter.open",
    "سوبيرجسون_بكج_اتوميكوريتيس_اتوميك_وريتير_تزامن": "superjson.pkg.atomicwrites.AtomicWriter.sync",
    "سوبيرجسون_بكج_اتوميكوريتيس_اتوميك_وريتير_جلب_فيليوبجيكت": "superjson.pkg.atomicwrites.AtomicWriter.get_fileobject",
    "سوبيرجسون_بكج_اتوميكوريتيس_اتوميك_وريتير_رولباك": "superjson.pkg.atomicwrites.AtomicWriter.rollback",
    "سوبيرجسون_بكج_اتوميكوريتيس_اتوميك_وريتير_كوميت": "superjson.pkg.atomicwrites.AtomicWriter.commit",
    "سوبيرجسون_بكج_اتوميكوريتيس_ريبلاك_اتوميك": "superjson.pkg.atomicwrites.replace_atomic",
    "سوبيرجسون_بكج_اتوميكوريتيس_موف_اتوميك": "superjson.pkg.atomicwrites.move_atomic",
    "سوبيرجسون_بكج_كومبريسليب_ديكومبريس": "superjson.pkg.compresslib.decompress",
    "سوبيرجسون_بكج_كومبريسليب_كومبريس": "superjson.pkg.compresslib.compress",
    "سوبيرجسون_كومينتس_ستريب_كومينت_سطر_ويث_سيمبول": "superjson.comments.strip_comment_line_with_symbol",
    "سوبيرجسون_كومينتس_ستريب_كومينتس": "superjson.comments.strip_comments",
    "سوبيرجسون_هيلبير_جلب_كلاس_اسم": "superjson.helper.get_class_name",
    "سوبيرجسون_وارنينج_برت_كونسول": "superjson.warning.prt_console",
}

SUPERJSON_CONSTS = {
    "سوبيرجسون_بكج_اتوميكوريتيس_PY2": "superjson.pkg.atomicwrites.PY2",
    "سوبيرجسون_بكج_اتوميكوريتيس_افتراضي_MODE": "superjson.pkg.atomicwrites.DEFAULT_MODE",
    "سوبيرجسون_بكج_كومبريسليب_PY2": "superjson.pkg.compresslib.PY2",
    "سوبيرجسون_بكج_كومبريسليب_PY3": "superjson.pkg.compresslib.PY3",
    "سوبيرجسون_بكج_كومبريسليب_أقصى_حجم": "superjson.pkg.compresslib.MAXSIZE",
    "سوبيرجسون_وارنينج_WARN_MSG": "superjson.warning.WARN_MSG",
}

IMPORT_MODULES = ['superjson', 'superjson.comments', 'superjson.helper', 'superjson.pkg.atomicwrites', 'superjson.pkg.compresslib', 'superjson.warning']
IMPORT_CHECK = r"(?<![\w.])(?:superjson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUPERJSON_HELP = [
    "# superjson - مكتبة superjson للغة APL",
]

_SUPERJSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _superjson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUPERJSON_CONSTS:
        return SUPERJSON_CONSTS[word]
    if word in SUPERJSON_FUNCS:
        return SUPERJSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUPERJSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUPERJSON_TOKEN.sub(_superjson_replace, text)
