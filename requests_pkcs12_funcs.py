"""مولّد تلقائياً — مكتبة requests_pkcs12 لـ APL.

مكتبة requests_pkcs12 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية requests_pkcs12، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REQUESTS_PKCS12_FUNCS = {
    "ريكويستس_بكس_12_احذف": "requests_pkcs12.delete",
    "ريكويستس_بكس_12_باتش": "requests_pkcs12.patch",
    "ريكويستس_بكس_12_بكس_12_ادابتير": "requests_pkcs12.Pkcs12Adapter",
    "ريكويستس_بكس_12_بكس_12_ادابتير_بروكسي_ماناجير_فور": "requests_pkcs12.Pkcs12Adapter.proxy_manager_for",
    "ريكويستس_بكس_12_بكس_12_ادابتير_سيرت_فيريفي": "requests_pkcs12.Pkcs12Adapter.cert_verify",
    "ريكويستس_بكس_12_بكس_12_ادابتير_سيند": "requests_pkcs12.Pkcs12Adapter.send",
    "ريكويستس_بكس_12_بكس_12_ادابتير_ينيت_بولماناجير": "requests_pkcs12.Pkcs12Adapter.init_poolmanager",
    "ريكويستس_بكس_12_بوت": "requests_pkcs12.put",
    "ريكويستس_بكس_12_بوست": "requests_pkcs12.post",
    "ريكويستس_بكس_12_تيست": "requests_pkcs12.test",
    "ريكويستس_بكس_12_جلب": "requests_pkcs12.get",
    "ريكويستس_بكس_12_خيارات": "requests_pkcs12.options",
    "ريكويستس_بكس_12_رأس": "requests_pkcs12.head",
    "ريكويستس_بكس_12_ريكويست": "requests_pkcs12.request",
}

REQUESTS_PKCS12_CONSTS = {
}

IMPORT_MODULES = ['requests_pkcs12']
IMPORT_CHECK = r"(?<![\w.])(?:requests_pkcs12)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REQUESTS_PKCS12_HELP = [
    "# requests_pkcs12 - مكتبة requests_pkcs12 للغة APL",
]

_REQUESTS_PKCS12_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _requests_pkcs12_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REQUESTS_PKCS12_CONSTS:
        return REQUESTS_PKCS12_CONSTS[word]
    if word in REQUESTS_PKCS12_FUNCS:
        return REQUESTS_PKCS12_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REQUESTS_PKCS12_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REQUESTS_PKCS12_TOKEN.sub(_requests_pkcs12_replace, text)
