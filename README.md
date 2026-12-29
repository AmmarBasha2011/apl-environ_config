Last updated: 2026-12-06

# مكتبة environ_config للغة APL

مكتبة environ للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `environ`.

## التثبيت

```
عمار مكتبة تحميل environ_config
```

أو من داخل مشروعك:

```apl
استورد environ
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `environ`، فلازم تكون متسطبة:

```
pip install environ-config
```

## الكلمات اللي بتضيفها

**8 عنصراً عربياً** (الدوال: 7، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينفيرون_سيكريتس_اوسم_سيكريتس_ماناجير_سيكريتس` | `environ.secrets.awssm.SecretsManagerSecrets` | دالة |
| `ينفيرون_سيكريتس_اوسم_سيكريتس_ماناجير_سيكريتس_سيكريت` | `environ.secrets.awssm.SecretsManagerSecrets.secret` | دالة |
| `ينفيرون_سيكريتس_اوسم_كونفيرت_سيكريت` | `environ.secrets.awssm.convert_secret` | دالة |
| `ينفيرون_يكسيبتيونس_إعداد_خطأ` | `environ.exceptions.ConfigError` | دالة |
| `ينفيرون_يكسيبتيونس_ميسينج_سيكريت_خطأ` | `environ.exceptions.MissingSecretError` | دالة |
| `ينفيرون_يكسيبتيونس_ميسينج_سيكريت_يمبليمينتاتيون_خطأ` | `environ.exceptions.MissingSecretImplementationError` | دالة |
| `ينفيرون_يكسيبتيونس_ميسينج_ينف_قيمة_خطأ` | `environ.exceptions.MissingEnvValueError` | دالة |
| `ينفيرون_سيكريتس_اوسم_CNF_KEY` | `environ.secrets.awssm.CNF_KEY` | ثابت |
