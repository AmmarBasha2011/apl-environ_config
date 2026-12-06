"""مولّد تلقائياً — مكتبة environ_config لـ APL.

مكتبة environ للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية environ، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENVIRON_CONFIG_FUNCS = {
    "ينفيرون_سيكريتس_اوسم_سيكريتس_ماناجير_سيكريتس": "environ.secrets.awssm.SecretsManagerSecrets",
    "ينفيرون_سيكريتس_اوسم_سيكريتس_ماناجير_سيكريتس_سيكريت": "environ.secrets.awssm.SecretsManagerSecrets.secret",
    "ينفيرون_سيكريتس_اوسم_كونفيرت_سيكريت": "environ.secrets.awssm.convert_secret",
    "ينفيرون_يكسيبتيونس_إعداد_خطأ": "environ.exceptions.ConfigError",
    "ينفيرون_يكسيبتيونس_ميسينج_سيكريت_خطأ": "environ.exceptions.MissingSecretError",
    "ينفيرون_يكسيبتيونس_ميسينج_سيكريت_يمبليمينتاتيون_خطأ": "environ.exceptions.MissingSecretImplementationError",
    "ينفيرون_يكسيبتيونس_ميسينج_ينف_قيمة_خطأ": "environ.exceptions.MissingEnvValueError",
}

ENVIRON_CONFIG_CONSTS = {
    "ينفيرون_سيكريتس_اوسم_CNF_KEY": "environ.secrets.awssm.CNF_KEY",
}

IMPORT_MODULES = ['environ', 'environ.exceptions', 'environ.secrets.awssm']
IMPORT_CHECK = r"(?<![\w.])(?:environ)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENVIRON_CONFIG_HELP = [
    "# environ_config - مكتبة environ للغة APL",
]

_ENVIRON_CONFIG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _environ_config_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENVIRON_CONFIG_CONSTS:
        return ENVIRON_CONFIG_CONSTS[word]
    if word in ENVIRON_CONFIG_FUNCS:
        return ENVIRON_CONFIG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENVIRON_CONFIG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENVIRON_CONFIG_TOKEN.sub(_environ_config_replace, text)
