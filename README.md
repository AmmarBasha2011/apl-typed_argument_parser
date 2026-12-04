# مكتبة typed_argument_parser للغة APL

مكتبة tap للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tap`.

## التثبيت

```
عمار مكتبة تحميل typed_argument_parser
```

أو من داخل مشروعك:

```apl
استورد tap
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tap`، فلازم تكون متسطبة:

```
pip install typed-argument-parser
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 40، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تاب_تاب_تاب` | `tap.tap.Tap` | دالة |
| `تاب_تاب_تاب_أضف_ارجومينت` | `tap.tap.Tap.add_argument` | دالة |
| `تاب_تاب_تاب_أضف_سوبارسير` | `tap.tap.Tap.add_subparser` | دالة |
| `تاب_تاب_تاب_أضف_سوبارسيرس` | `tap.tap.Tap.add_subparsers` | دالة |
| `تاب_تاب_تاب_اس_قاموس` | `tap.tap.Tap.as_dict` | دالة |
| `تاب_تاب_تاب_بارس_ارجس` | `tap.tap.Tap.parse_args` | دالة |
| `تاب_تاب_تاب_بروسيس_ارجس` | `tap.tap.Tap.process_args` | دالة |
| `تاب_تاب_تاب_جلب_ريبرودوسيبيليتي_معلومات` | `tap.tap.Tap.get_reproducibility_info` | دالة |
| `تاب_تاب_تاب_حمّل` | `tap.tap.Tap.load` | دالة |
| `تاب_تاب_تاب_ساف` | `tap.tap.Tap.save` | دالة |
| `تاب_تاب_تاب_فروم_قاموس` | `tap.tap.Tap.from_dict` | دالة |
| `تاب_تاب_تاب_كونفيجور` | `tap.tap.Tap.configure` | دالة |
| `تاب_وتيلس_اس_بيثون_وبجيكت` | `tap.utils.as_python_object` | دالة |
| `تاب_وتيلس_بولين_نوع` | `tap.utils.boolean_type` | دالة |
| `تاب_وتيلس_تشيك_اوتبوت` | `tap.utils.check_output` | دالة |
| `تاب_وتيلس_توكينيز_ساورك` | `tap.utils.tokenize_source` | دالة |
| `تاب_وتيلس_جلب_ارجومينت_اسم` | `tap.utils.get_argument_name` | دالة |
| `تاب_وتيلس_جلب_ديست` | `tap.utils.get_dest` | دالة |
| `تاب_وتيلس_جلب_سوبسيكوينت_اسيجن_أسطر` | `tap.utils.get_subsequent_assign_lines` | دالة |
| `تاب_وتيلس_جلب_كلاس_فاريابليس` | `tap.utils.get_class_variables` | دالة |
| `تاب_وتيلس_جلب_كلاس_كولومن` | `tap.utils.get_class_column` | دالة |
| `تاب_وتيلس_جلب_ليتيرالس` | `tap.utils.get_literals` | دالة |
| `تاب_وتيلس_جلب_وريجين` | `tap.utils.get_origin` | دالة |
| `تاب_وتيلس_جيت_معلومات` | `tap.utils.GitInfo` | دالة |
| `تاب_وتيلس_جيت_معلومات_جلب_جيت_روت` | `tap.utils.GitInfo.get_git_root` | دالة |
| `تاب_وتيلس_جيت_معلومات_جلب_جيت_فيرسيون` | `tap.utils.GitInfo.get_git_version` | دالة |
| `تاب_وتيلس_جيت_معلومات_جلب_جيت_هاش` | `tap.utils.GitInfo.get_git_hash` | دالة |
| `تاب_وتيلس_جيت_معلومات_جلب_جيت_ورل` | `tap.utils.GitInfo.get_git_url` | دالة |
| `تاب_وتيلس_جيت_معلومات_يملك_جيت` | `tap.utils.GitInfo.has_git` | دالة |
| `تاب_وتيلس_جيت_معلومات_يملك_ونكوميتيد_تشانجيس` | `tap.utils.GitInfo.has_uncommitted_changes` | دالة |
| `تاب_وتيلس_ديفين_بيثون_وبجيكت_ينكودير` | `tap.utils.define_python_object_encoder` | دالة |
| `تاب_وتيلس_ساورك_سطر_إلى_توكينس` | `tap.utils.source_line_to_tokens` | دالة |
| `تاب_وتيلس_صف_نوع_ينفورسير` | `tap.utils.TupleTypeEnforcer` | دالة |
| `تاب_وتيلس_موك_صف` | `tap.utils.MockTuple` | دالة |
| `تاب_وتيلس_نوع_إلى_نص` | `tap.utils.type_to_str` | دالة |
| `تاب_وتيلس_هل_بوسيتيونال_ارج` | `tap.utils.is_positional_arg` | دالة |
| `تاب_وتيلس_هل_خيار_ارج` | `tap.utils.is_option_arg` | دالة |
| `تاب_وتيلس_هل_ليتيرال_نوع` | `tap.utils.is_literal_type` | دالة |
| `تاب_وتيلس_ونبيكلابل_وبجيكت` | `tap.utils.UnpicklableObject` | دالة |
| `تاب_وتيلس_ينفورك_ريبرودوسيبيليتي` | `tap.utils.enforce_reproducibility` | دالة |
| `تاب_وتيلس_NO_تشانجيس_ستاتوس` | `tap.utils.NO_CHANGES_STATUS` | ثابت |
