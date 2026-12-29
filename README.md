Last updated: 2026-12-04

# مكتبة sshpubkeys للغة APL

مكتبة sshpubkeys للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sshpubkeys`.

## التثبيت

```
عمار مكتبة تحميل sshpubkeys
```

أو من داخل مشروعك:

```apl
استورد sshpubkeys
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sshpubkeys`، فلازم تكون متسطبة:

```
pip install sshpubkeys
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 31، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سشبوبكيس_مفاتيح_SSH_مفتاح` | `sshpubkeys.keys.SSHKey` | دالة |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_بارس` | `sshpubkeys.keys.SSHKey.parse` | دالة |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_بارس_خيارات` | `sshpubkeys.keys.SSHKey.parse_options` | دالة |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_ديكود_مفتاح` | `sshpubkeys.keys.SSHKey.decode_key` | دالة |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_ريسيت` | `sshpubkeys.keys.SSHKey.reset` | دالة |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_هاش` | `sshpubkeys.keys.SSHKey.hash` | دالة |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_هاش_شا_256` | `sshpubkeys.keys.SSHKey.hash_sha256` | دالة |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_هاش_شا_512` | `sshpubkeys.keys.SSHKey.hash_sha512` | دالة |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_هاش_مد_5` | `sshpubkeys.keys.SSHKey.hash_md5` | دالة |
| `سشبوبكيس_مفاتيح_اوثوريزيد_مفاتيح_ملف` | `sshpubkeys.keys.AuthorizedKeysFile` | دالة |
| `سشبوبكيس_مفاتيح_اوثوريزيد_مفاتيح_ملف_بارس` | `sshpubkeys.keys.AuthorizedKeysFile.parse` | دالة |
| `سشبوبكيس_يكسيبتيونس_تو_شورت_مفتاح_استثناء` | `sshpubkeys.exceptions.TooShortKeyException` | دالة |
| `سشبوبكيس_يكسيبتيونس_تو_شورت_مفتاح_خطأ` | `sshpubkeys.exceptions.TooShortKeyError` | دالة |
| `سشبوبكيس_يكسيبتيونس_تو_لونج_مفتاح_استثناء` | `sshpubkeys.exceptions.TooLongKeyException` | دالة |
| `سشبوبكيس_يكسيبتيونس_تو_لونج_مفتاح_خطأ` | `sshpubkeys.exceptions.TooLongKeyError` | دالة |
| `سشبوبكيس_يكسيبتيونس_مالفورميد_بيانات_استثناء` | `sshpubkeys.exceptions.MalformedDataException` | دالة |
| `سشبوبكيس_يكسيبتيونس_مالفورميد_بيانات_خطأ` | `sshpubkeys.exceptions.MalformedDataError` | دالة |
| `سشبوبكيس_يكسيبتيونس_ميسينج_مانداتوري_خيار_قيمة_استثناء` | `sshpubkeys.exceptions.MissingMandatoryOptionValueException` | دالة |
| `سشبوبكيس_يكسيبتيونس_ميسينج_مانداتوري_خيار_قيمة_خطأ` | `sshpubkeys.exceptions.MissingMandatoryOptionValueError` | دالة |
| `سشبوبكيس_يكسيبتيونس_ونكنون_خيار_اسم_استثناء` | `sshpubkeys.exceptions.UnknownOptionNameException` | دالة |
| `سشبوبكيس_يكسيبتيونس_ونكنون_خيار_اسم_خطأ` | `sshpubkeys.exceptions.UnknownOptionNameError` | دالة |
| `سشبوبكيس_يكسيبتيونس_ينفاليد_خيار_اسم_استثناء` | `sshpubkeys.exceptions.InvalidOptionNameException` | دالة |
| `سشبوبكيس_يكسيبتيونس_ينفاليد_خيار_اسم_خطأ` | `sshpubkeys.exceptions.InvalidOptionNameError` | دالة |
| `سشبوبكيس_يكسيبتيونس_ينفاليد_خيارات_استثناء` | `sshpubkeys.exceptions.InvalidOptionsException` | دالة |
| `سشبوبكيس_يكسيبتيونس_ينفاليد_خيارات_خطأ` | `sshpubkeys.exceptions.InvalidOptionsError` | دالة |
| `سشبوبكيس_يكسيبتيونس_ينفاليد_مفتاح_استثناء` | `sshpubkeys.exceptions.InvalidKeyException` | دالة |
| `سشبوبكيس_يكسيبتيونس_ينفاليد_مفتاح_خطأ` | `sshpubkeys.exceptions.InvalidKeyError` | دالة |
| `سشبوبكيس_يكسيبتيونس_ينفاليد_مفتاح_طول_استثناء` | `sshpubkeys.exceptions.InvalidKeyLengthException` | دالة |
| `سشبوبكيس_يكسيبتيونس_ينفاليد_مفتاح_طول_خطأ` | `sshpubkeys.exceptions.InvalidKeyLengthError` | دالة |
| `سشبوبكيس_يكسيبتيونس_ينفاليد_نوع_استثناء` | `sshpubkeys.exceptions.InvalidTypeException` | دالة |
| `سشبوبكيس_يكسيبتيونس_ينفاليد_نوع_خطأ` | `sshpubkeys.exceptions.InvalidTypeError` | دالة |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_DSA_MAX_طول_LOOSE` | `sshpubkeys.keys.SSHKey.DSA_MAX_LENGTH_LOOSE` | ثابت |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_DSA_MAX_طول_صارم` | `sshpubkeys.keys.SSHKey.DSA_MAX_LENGTH_STRICT` | ثابت |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_DSA_MIN_طول_LOOSE` | `sshpubkeys.keys.SSHKey.DSA_MIN_LENGTH_LOOSE` | ثابت |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_DSA_MIN_طول_صارم` | `sshpubkeys.keys.SSHKey.DSA_MIN_LENGTH_STRICT` | ثابت |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_DSA_N_طول` | `sshpubkeys.keys.SSHKey.DSA_N_LENGTH` | ثابت |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_INT_LEN` | `sshpubkeys.keys.SSHKey.INT_LEN` | ثابت |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_RSA_MAX_طول_LOOSE` | `sshpubkeys.keys.SSHKey.RSA_MAX_LENGTH_LOOSE` | ثابت |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_RSA_MAX_طول_صارم` | `sshpubkeys.keys.SSHKey.RSA_MAX_LENGTH_STRICT` | ثابت |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_RSA_MIN_طول_LOOSE` | `sshpubkeys.keys.SSHKey.RSA_MIN_LENGTH_LOOSE` | ثابت |
| `سشبوبكيس_مفاتيح_SSH_مفتاح_RSA_MIN_طول_صارم` | `sshpubkeys.keys.SSHKey.RSA_MIN_LENGTH_STRICT` | ثابت |
