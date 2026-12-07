# مكتبة pyjsonpatch للغة APL

مكتبة pyjsonpatch للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyjsonpatch`.

## التثبيت

```
عمار مكتبة تحميل pyjsonpatch
```

أو من داخل مشروعك:

```apl
استورد pyjsonpatch
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyjsonpatch`، فلازم تكون متسطبة:

```
pip install pyjsonpatch
```

## الكلمات اللي بتضيفها

**13 عنصراً عربياً** (الدوال: 13، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيجسونباتش_أنواع_أضف_وبيراتيون` | `pyjsonpatch.types.AddOperation` | دالة |
| `بيجسونباتش_أنواع_ابلي_نتيجة` | `pyjsonpatch.types.ApplyResult` | دالة |
| `بيجسونباتش_أنواع_احذف_وبيراتيون` | `pyjsonpatch.types.RemoveOperation` | دالة |
| `بيجسونباتش_أنواع_انسخ_وبيراتيون` | `pyjsonpatch.types.CopyOperation` | دالة |
| `بيجسونباتش_أنواع_تيست_وبيراتيون` | `pyjsonpatch.types.TestOperation` | دالة |
| `بيجسونباتش_أنواع_ريبلاك_وبيراتيون` | `pyjsonpatch.types.ReplaceOperation` | دالة |
| `بيجسونباتش_أنواع_موف_وبيراتيون` | `pyjsonpatch.types.MoveOperation` | دالة |
| `بيجسونباتش_ابلي_ابلي_باتش` | `pyjsonpatch.apply.apply_patch` | دالة |
| `بيجسونباتش_ابلي_ابلي_وبيراتيون` | `pyjsonpatch.apply.apply_operation` | دالة |
| `بيجسونباتش_ابلي_جلب_حسب_بوينتير` | `pyjsonpatch.apply.get_by_pointer` | دالة |
| `بيجسونباتش_جينيرات_جينيرات_باتش` | `pyjsonpatch.generate.generate_patch` | دالة |
| `بيجسونباتش_وتيلس_ونيسكاب_جسون_بتر` | `pyjsonpatch.utils.unescape_json_ptr` | دالة |
| `بيجسونباتش_وتيلس_يسكاب_جسون_بتر` | `pyjsonpatch.utils.escape_json_ptr` | دالة |
