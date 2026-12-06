# مكتبة opentimestamps_client للغة APL

مكتبة otsclient للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `otsclient`.

## التثبيت

```
عمار مكتبة تحميل opentimestamps_client
```

أو من داخل مشروعك:

```apl
استورد otsclient
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `otsclient`، فلازم تكون متسطبة:

```
pip install opentimestamps-client
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 30، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وتسكلينت_ارجس_بارس_وتس_ارجس` | `otsclient.args.parse_ots_args` | دالة |
| `وتسكلينت_ارجس_ماك_كومون_خيارات_ارج_بارسير` | `otsclient.args.make_common_options_arg_parser` | دالة |
| `وتسكلينت_ارجس_هاندل_كومون_خيارات` | `otsclient.args.handle_common_options` | دالة |
| `وتسكلينت_جيت_اكتب_اسي_ارموريد` | `otsclient.git.write_ascii_armored` | دالة |
| `وتسكلينت_جيت_جبج_غلاف_مين` | `otsclient.git_gpg_wrapper.main` | دالة |
| `وتسكلينت_جيت_جد_ستامب_بدء` | `otsclient.git.find_stamp_start` | دالة |
| `وتسكلينت_جيت_ديسيرياليز_اسي_ارموريد_تيميستامب` | `otsclient.git.deserialize_ascii_armored_timestamp` | دالة |
| `وتسكلينت_جيت_هاش_سيجنيد_كوميت` | `otsclient.git.hash_signed_commit` | دالة |
| `وتسكلينت_جيت_يكستراكت_سيج_فروم_جيت_كوميت` | `otsclient.git.extract_sig_from_git_commit` | دالة |
| `وتسكلينت_ذاكرة_مؤقتة_تيميستامب_ذاكرة_مؤقتة` | `otsclient.cache.TimestampCache` | دالة |
| `وتسكلينت_ذاكرة_مؤقتة_تيميستامب_ذاكرة_مؤقتة_ميرج` | `otsclient.cache.TimestampCache.merge` | دالة |
| `وتسكلينت_كمدس_إنشاء_تيميستامب` | `otsclient.cmds.create_timestamp` | دالة |
| `وتسكلينت_كمدس_برون_تري` | `otsclient.cmds.prune_tree` | دالة |
| `وتسكلينت_كمدس_برون_تيميستامب` | `otsclient.cmds.prune_timestamp` | دالة |
| `وتسكلينت_كمدس_برون_كوماند` | `otsclient.cmds.prune_command` | دالة |
| `وتسكلينت_كمدس_تجاهل_اتيستاتيونس` | `otsclient.cmds.discard_attestations` | دالة |
| `وتسكلينت_كمدس_تجاهل_سوبوبتيمال` | `otsclient.cmds.discard_suboptimal` | دالة |
| `وتسكلينت_كمدس_جلب_تيميستامب_ويثين` | `otsclient.cmds.get_timestamp_within` | دالة |
| `وتسكلينت_كمدس_جيت_يكستراكت_كوماند` | `otsclient.cmds.git_extract_command` | دالة |
| `وتسكلينت_كمدس_ريموت_كاليندار` | `otsclient.cmds.remote_calendar` | دالة |
| `وتسكلينت_كمدس_ستامب_كوماند` | `otsclient.cmds.stamp_command` | دالة |
| `وتسكلينت_كمدس_سوبميت_اسينك` | `otsclient.cmds.submit_async` | دالة |
| `وتسكلينت_كمدس_فيريفي_تيميستامب` | `otsclient.cmds.verify_timestamp` | دالة |
| `وتسكلينت_كمدس_فيريفي_كل_اتيستاتيونس` | `otsclient.cmds.verify_all_attestations` | دالة |
| `وتسكلينت_كمدس_فيريفي_كوماند` | `otsclient.cmds.verify_command` | دالة |
| `وتسكلينت_كمدس_معلومات_كوماند` | `otsclient.cmds.info_command` | دالة |
| `وتسكلينت_كمدس_هل_تيميستامب_كومبليت` | `otsclient.cmds.is_timestamp_complete` | دالة |
| `وتسكلينت_كمدس_وبجراد_تيميستامب` | `otsclient.cmds.upgrade_timestamp` | دالة |
| `وتسكلينت_كمدس_وبجراد_كوماند` | `otsclient.cmds.upgrade_command` | دالة |
| `وتسكلينت_وتس_مين` | `otsclient.ots.main` | دالة |
| `وتسكلينت_جيت_ASCII_ARMOR_فوتير` | `otsclient.git.ASCII_ARMOR_FOOTER` | ثابت |
| `وتسكلينت_جيت_ASCII_ARMOR_هيدير` | `otsclient.git.ASCII_ARMOR_HEADER` | ثابت |
| `وتسكلينت_جيت_PGP_ARMOR_فوتير` | `otsclient.git.PGP_ARMOR_FOOTER` | ثابت |
| `وتسكلينت_جيت_PGP_ARMOR_هيدير` | `otsclient.git.PGP_ARMOR_HEADER` | ثابت |
| `وتسكلينت_كمدس_OP_ريتورن` | `otsclient.cmds.OP_RETURN` | ثابت |
