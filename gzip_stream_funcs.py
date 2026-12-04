"""مولّد تلقائياً — مكتبة gzip_stream لـ APL.

مكتبة gzip_stream للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gzip_stream، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GZIP_STREAM_FUNCS = {
    "جزيب_تدفق_GZIP_كومبريسيد_تدفق": "gzip_stream.GZIPCompressedStream",
    "جزيب_تدفق_GZIP_كومبريسيد_تدفق_ريدابل": "gzip_stream.GZIPCompressedStream.readable",
    "جزيب_تدفق_GZIP_كومبريسيد_تدفق_ريدينتو": "gzip_stream.GZIPCompressedStream.readinto",
    "جزيب_تدفق_أساس_اسينك_ريدير": "gzip_stream.BaseAsyncReader",
    "جزيب_تدفق_أساس_اسينك_ريدير_اقرأ": "gzip_stream.BaseAsyncReader.read",
    "جزيب_تدفق_أساس_اسينك_مكرر_ريدير": "gzip_stream.BaseAsyncIteratorReader",
    "جزيب_تدفق_اسينك_GZIP_ديكومبريسيد_تدفق": "gzip_stream.AsyncGZIPDecompressedStream",
    "جزيب_تدفق_اسينك_GZIP_ديكومبريسيد_تدفق_اقرأ": "gzip_stream.AsyncGZIPDecompressedStream.read",
    "جزيب_تدفق_كومبريسيد_نوع": "gzip_stream.CompressedType",
}

GZIP_STREAM_CONSTS = {
    "جزيب_تدفق_بوفير_SIZE": "gzip_stream.BUFFER_SIZE",
}

IMPORT_MODULES = ['gzip_stream']
IMPORT_CHECK = r"(?<![\w.])(?:gzip_stream)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GZIP_STREAM_HELP = [
    "# gzip_stream - مكتبة gzip_stream للغة APL",
]

_GZIP_STREAM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gzip_stream_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GZIP_STREAM_CONSTS:
        return GZIP_STREAM_CONSTS[word]
    if word in GZIP_STREAM_FUNCS:
        return GZIP_STREAM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GZIP_STREAM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GZIP_STREAM_TOKEN.sub(_gzip_stream_replace, text)
