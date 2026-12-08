"""مولّد تلقائياً — مكتبة embedsim لـ APL.

مكتبة embedsim للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية embedsim، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EMBEDSIM_FUNCS = {
    "يمبيدسيم_باكيندس_افتح_AI_باكيند": "embedsim.backends.OpenAIBackend",
    "يمبيدسيم_باكيندس_افتح_AI_باكيند_ينكود": "embedsim.backends.OpenAIBackend.encode",
    "يمبيدسيم_باكيندس_سينتينك_ترانسفورمير_باكيند": "embedsim.backends.SentenceTransformerBackend",
    "يمبيدسيم_باكيندس_سينتينك_ترانسفورمير_باكيند_ينكود": "embedsim.backends.SentenceTransformerBackend.encode",
    "يمبيدسيم_باكيندس_يمبيدينج_باكيند": "embedsim.backends.EmbeddingBackend",
    "يمبيدسيم_باكيندس_يمبيدينج_باكيند_ينكود": "embedsim.backends.EmbeddingBackend.encode",
    "يمبيدسيم_يمبيدسيم_بيرسيم": "embedsim.embedsim.pairsim",
    "يمبيدسيم_يمبيدسيم_جراوبسيم": "embedsim.embedsim.groupsim",
    "يمبيدسيم_يمبيدسيم_موديل_إعداد": "embedsim.embedsim.ModelConfig",
}

EMBEDSIM_CONSTS = {
}

IMPORT_MODULES = ['embedsim', 'embedsim.backends', 'embedsim.embedsim']
IMPORT_CHECK = r"(?<![\w.])(?:embedsim)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EMBEDSIM_HELP = [
    "# embedsim - مكتبة embedsim للغة APL",
]

_EMBEDSIM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _embedsim_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EMBEDSIM_CONSTS:
        return EMBEDSIM_CONSTS[word]
    if word in EMBEDSIM_FUNCS:
        return EMBEDSIM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EMBEDSIM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EMBEDSIM_TOKEN.sub(_embedsim_replace, text)
