"""مولّد تلقائياً — مكتبة sshpubkeys لـ APL.

مكتبة sshpubkeys للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sshpubkeys، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SSHPUBKEYS_FUNCS = {
    "سشبوبكيس_مفاتيح_SSH_مفتاح": "sshpubkeys.keys.SSHKey",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_بارس": "sshpubkeys.keys.SSHKey.parse",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_بارس_خيارات": "sshpubkeys.keys.SSHKey.parse_options",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_ديكود_مفتاح": "sshpubkeys.keys.SSHKey.decode_key",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_ريسيت": "sshpubkeys.keys.SSHKey.reset",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_هاش": "sshpubkeys.keys.SSHKey.hash",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_هاش_شا_256": "sshpubkeys.keys.SSHKey.hash_sha256",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_هاش_شا_512": "sshpubkeys.keys.SSHKey.hash_sha512",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_هاش_مد_5": "sshpubkeys.keys.SSHKey.hash_md5",
    "سشبوبكيس_مفاتيح_اوثوريزيد_مفاتيح_ملف": "sshpubkeys.keys.AuthorizedKeysFile",
    "سشبوبكيس_مفاتيح_اوثوريزيد_مفاتيح_ملف_بارس": "sshpubkeys.keys.AuthorizedKeysFile.parse",
    "سشبوبكيس_يكسيبتيونس_تو_شورت_مفتاح_استثناء": "sshpubkeys.exceptions.TooShortKeyException",
    "سشبوبكيس_يكسيبتيونس_تو_شورت_مفتاح_خطأ": "sshpubkeys.exceptions.TooShortKeyError",
    "سشبوبكيس_يكسيبتيونس_تو_لونج_مفتاح_استثناء": "sshpubkeys.exceptions.TooLongKeyException",
    "سشبوبكيس_يكسيبتيونس_تو_لونج_مفتاح_خطأ": "sshpubkeys.exceptions.TooLongKeyError",
    "سشبوبكيس_يكسيبتيونس_مالفورميد_بيانات_استثناء": "sshpubkeys.exceptions.MalformedDataException",
    "سشبوبكيس_يكسيبتيونس_مالفورميد_بيانات_خطأ": "sshpubkeys.exceptions.MalformedDataError",
    "سشبوبكيس_يكسيبتيونس_ميسينج_مانداتوري_خيار_قيمة_استثناء": "sshpubkeys.exceptions.MissingMandatoryOptionValueException",
    "سشبوبكيس_يكسيبتيونس_ميسينج_مانداتوري_خيار_قيمة_خطأ": "sshpubkeys.exceptions.MissingMandatoryOptionValueError",
    "سشبوبكيس_يكسيبتيونس_ونكنون_خيار_اسم_استثناء": "sshpubkeys.exceptions.UnknownOptionNameException",
    "سشبوبكيس_يكسيبتيونس_ونكنون_خيار_اسم_خطأ": "sshpubkeys.exceptions.UnknownOptionNameError",
    "سشبوبكيس_يكسيبتيونس_ينفاليد_خيار_اسم_استثناء": "sshpubkeys.exceptions.InvalidOptionNameException",
    "سشبوبكيس_يكسيبتيونس_ينفاليد_خيار_اسم_خطأ": "sshpubkeys.exceptions.InvalidOptionNameError",
    "سشبوبكيس_يكسيبتيونس_ينفاليد_خيارات_استثناء": "sshpubkeys.exceptions.InvalidOptionsException",
    "سشبوبكيس_يكسيبتيونس_ينفاليد_خيارات_خطأ": "sshpubkeys.exceptions.InvalidOptionsError",
    "سشبوبكيس_يكسيبتيونس_ينفاليد_مفتاح_استثناء": "sshpubkeys.exceptions.InvalidKeyException",
    "سشبوبكيس_يكسيبتيونس_ينفاليد_مفتاح_خطأ": "sshpubkeys.exceptions.InvalidKeyError",
    "سشبوبكيس_يكسيبتيونس_ينفاليد_مفتاح_طول_استثناء": "sshpubkeys.exceptions.InvalidKeyLengthException",
    "سشبوبكيس_يكسيبتيونس_ينفاليد_مفتاح_طول_خطأ": "sshpubkeys.exceptions.InvalidKeyLengthError",
    "سشبوبكيس_يكسيبتيونس_ينفاليد_نوع_استثناء": "sshpubkeys.exceptions.InvalidTypeException",
    "سشبوبكيس_يكسيبتيونس_ينفاليد_نوع_خطأ": "sshpubkeys.exceptions.InvalidTypeError",
}

SSHPUBKEYS_CONSTS = {
    "سشبوبكيس_مفاتيح_SSH_مفتاح_DSA_MAX_طول_LOOSE": "sshpubkeys.keys.SSHKey.DSA_MAX_LENGTH_LOOSE",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_DSA_MAX_طول_صارم": "sshpubkeys.keys.SSHKey.DSA_MAX_LENGTH_STRICT",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_DSA_MIN_طول_LOOSE": "sshpubkeys.keys.SSHKey.DSA_MIN_LENGTH_LOOSE",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_DSA_MIN_طول_صارم": "sshpubkeys.keys.SSHKey.DSA_MIN_LENGTH_STRICT",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_DSA_N_طول": "sshpubkeys.keys.SSHKey.DSA_N_LENGTH",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_INT_LEN": "sshpubkeys.keys.SSHKey.INT_LEN",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_RSA_MAX_طول_LOOSE": "sshpubkeys.keys.SSHKey.RSA_MAX_LENGTH_LOOSE",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_RSA_MAX_طول_صارم": "sshpubkeys.keys.SSHKey.RSA_MAX_LENGTH_STRICT",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_RSA_MIN_طول_LOOSE": "sshpubkeys.keys.SSHKey.RSA_MIN_LENGTH_LOOSE",
    "سشبوبكيس_مفاتيح_SSH_مفتاح_RSA_MIN_طول_صارم": "sshpubkeys.keys.SSHKey.RSA_MIN_LENGTH_STRICT",
}

IMPORT_MODULES = ['sshpubkeys', 'sshpubkeys.exceptions', 'sshpubkeys.keys']
IMPORT_CHECK = r"(?<![\w.])(?:sshpubkeys)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SSHPUBKEYS_HELP = [
    "# sshpubkeys - مكتبة sshpubkeys للغة APL",
]

_SSHPUBKEYS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sshpubkeys_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SSHPUBKEYS_CONSTS:
        return SSHPUBKEYS_CONSTS[word]
    if word in SSHPUBKEYS_FUNCS:
        return SSHPUBKEYS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SSHPUBKEYS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SSHPUBKEYS_TOKEN.sub(_sshpubkeys_replace, text)
