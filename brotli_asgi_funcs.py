"""مولّد تلقائياً — مكتبة brotli_asgi لـ APL.

مكتبة brotli_asgi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية brotli_asgi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BROTLI_ASGI_FUNCS = {
    "بروتلي_اسجي_بروتلي_ريسبوندير": "brotli_asgi.BrotliResponder",
    "بروتلي_اسجي_بروتلي_ريسبوندير_سيند_ويث_بروتلي": "brotli_asgi.BrotliResponder.send_with_brotli",
    "بروتلي_اسجي_بروتلي_ميدليوار": "brotli_asgi.BrotliMiddleware",
    "بروتلي_اسجي_نمط": "brotli_asgi.Mode",
    "بروتلي_اسجي_وناتاتشيد_سيند": "brotli_asgi.unattached_send",
}

BROTLI_ASGI_CONSTS = {
    "بروتلي_اسجي_MODE_FONT": "brotli_asgi.MODE_FONT",
    "بروتلي_اسجي_MODE_TEXT": "brotli_asgi.MODE_TEXT",
    "بروتلي_اسجي_MODE_جينيريك": "brotli_asgi.MODE_GENERIC",
}

IMPORT_MODULES = ['brotli_asgi']
IMPORT_CHECK = r"(?<![\w.])(?:brotli_asgi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BROTLI_ASGI_HELP = [
    "# brotli_asgi - مكتبة brotli_asgi للغة APL",
]

_BROTLI_ASGI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _brotli_asgi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BROTLI_ASGI_CONSTS:
        return BROTLI_ASGI_CONSTS[word]
    if word in BROTLI_ASGI_FUNCS:
        return BROTLI_ASGI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BROTLI_ASGI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BROTLI_ASGI_TOKEN.sub(_brotli_asgi_replace, text)
