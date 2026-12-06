# مكتبة dateformat للغة APL

مكتبة dateformat للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dateformat`.

## التثبيت

```
عمار مكتبة تحميل dateformat
```

أو من داخل مشروعك:

```apl
استورد dateformat
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dateformat`، فلازم تكون متسطبة:

```
pip install dateformat
```

## الكلمات اللي بتضيفها

**83 عنصراً عربياً** (الدوال: 58، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داتيفورمات_UTC_وفسيت_جزء` | `dateformat.UTCOffsetPart` | دالة |
| `داتيفورمات_UTC_وفسيت_جزء_أضف_فورمات_كونتيكست` | `dateformat.UTCOffsetPart.add_format_context` | دالة |
| `داتيفورمات_UTC_وفسيت_جزء_جوت_قيمة` | `dateformat.UTCOffsetPart.got_value` | دالة |
| `داتيفورمات_UTC_وفسيت_جزء_فورمات_جزء` | `dateformat.UTCOffsetPart.format_part` | دالة |
| `داتيفورمات_UTC_وفسيت_جزء_ينستال_سلسلة_هاندليرس` | `dateformat.UTCOffsetPart.install_chain_handlers` | دالة |
| `داتيفورمات_ام_بم_جزء` | `dateformat.AmPmPart` | دالة |
| `داتيفورمات_ام_بم_جزء_بريبار_بارس_كونتيكست` | `dateformat.AmPmPart.prepare_parse_context` | دالة |
| `داتيفورمات_ام_بم_جزء_جوت_قيمة` | `dateformat.AmPmPart.got_value` | دالة |
| `داتيفورمات_ام_بم_جزء_فورمات_جزء` | `dateformat.AmPmPart.format_part` | دالة |
| `داتيفورمات_ام_بم_جزء_ينستال_سلسلة_هاندليرس` | `dateformat.AmPmPart.install_chain_handlers` | دالة |
| `داتيفورمات_تاريخ_فورمات` | `dateformat.DateFormat` | دالة |
| `داتيفورمات_تاريخ_فورمات_بارس` | `dateformat.DateFormat.parse` | دالة |
| `داتيفورمات_تاريخ_فورمات_جزء` | `dateformat.DateFormatPart` | دالة |
| `داتيفورمات_تاريخ_فورمات_جزء_بارسير_ري` | `dateformat.DateFormatPart.parser_re` | دالة |
| `داتيفورمات_تاريخ_فورمات_جزء_فورمات_جزء` | `dateformat.DateFormatPart.format_part` | دالة |
| `داتيفورمات_تاريخ_فورمات_جزء_قسّم_سبيك` | `dateformat.DateFormatPart.partition_spec` | دالة |
| `داتيفورمات_تاريخ_فورمات_جزء_ينستال_سلسلة_هاندليرس` | `dateformat.DateFormatPart.install_chain_handlers` | دالة |
| `داتيفورمات_تاريخ_فورمات_فورمات` | `dateformat.DateFormat.format` | دالة |
| `داتيفورمات_تاريخ_فورمات_مطابقات_فورمات` | `dateformat.DateFormat.matches_format` | دالة |
| `داتيفورمات_تيميستامب_جزء` | `dateformat.TimestampPart` | دالة |
| `داتيفورمات_تيميستامب_جزء_جوت_قيمة` | `dateformat.TimestampPart.got_value` | دالة |
| `داتيفورمات_تيميستامب_جزء_فورمات_جزء` | `dateformat.TimestampPart.format_part` | دالة |
| `داتيفورمات_ساعة_جزء` | `dateformat.HourPart` | دالة |
| `داتيفورمات_ساعة_جزء_بارسير_ري` | `dateformat.HourPart.parser_re` | دالة |
| `داتيفورمات_ساعة_جزء_فورمات_جزء` | `dateformat.HourPart.format_part` | دالة |
| `داتيفورمات_سيمبل_جزء` | `dateformat.SimplePart` | دالة |
| `داتيفورمات_سيمبل_جزء_فورمات_جزء` | `dateformat.SimplePart.format_part` | دالة |
| `داتيفورمات_شهر_اسم_جزء` | `dateformat.MonthNamePart` | دالة |
| `داتيفورمات_شهر_اسم_جزء_جوت_قيمة` | `dateformat.MonthNamePart.got_value` | دالة |
| `داتيفورمات_شهر_اسم_جزء_فورمات_جزء` | `dateformat.MonthNamePart.format_part` | دالة |
| `داتيفورمات_شورت_سنة_جزء` | `dateformat.ShortYearPart` | دالة |
| `داتيفورمات_شورت_سنة_جزء_جوت_قيمة` | `dateformat.ShortYearPart.got_value` | دالة |
| `داتيفورمات_شورت_سنة_جزء_فورمات_جزء` | `dateformat.ShortYearPart.format_part` | دالة |
| `داتيفورمات_شورت_شهر_اسم_جزء` | `dateformat.ShortMonthNamePart` | دالة |
| `داتيفورمات_شورت_شهر_اسم_جزء_فورمات_جزء` | `dateformat.ShortMonthNamePart.format_part` | دالة |
| `داتيفورمات_شورت_ويكدي_اسم_جزء` | `dateformat.ShortWeekdayNamePart` | دالة |
| `داتيفورمات_شورت_ويكدي_اسم_جزء_فورمات_جزء` | `dateformat.ShortWeekdayNamePart.format_part` | دالة |
| `داتيفورمات_كسري_ثانية` | `dateformat.FractionalSecond` | دالة |
| `داتيفورمات_كسري_ثانية_جوت_قيمة` | `dateformat.FractionalSecond.got_value` | دالة |
| `داتيفورمات_كسري_ثانية_فورمات_جزء` | `dateformat.FractionalSecond.format_part` | دالة |
| `داتيفورمات_ميكروسيكوند_جزء` | `dateformat.MicrosecondPart` | دالة |
| `داتيفورمات_ميكروسيكوند_جزء_جوت_قيمة` | `dateformat.MicrosecondPart.got_value` | دالة |
| `داتيفورمات_ميكروسيكوند_جزء_فورمات_جزء` | `dateformat.MicrosecondPart.format_part` | دالة |
| `داتيفورمات_ناميد_تيميزيون_جزء` | `dateformat.NamedTimezeonePart` | دالة |
| `داتيفورمات_ناميد_تيميزيون_جزء_أضف_فورمات_كونتيكست` | `dateformat.NamedTimezeonePart.add_format_context` | دالة |
| `داتيفورمات_ناميد_تيميزيون_جزء_جوت_قيمة` | `dateformat.NamedTimezeonePart.got_value` | دالة |
| `داتيفورمات_ناميد_تيميزيون_جزء_فورمات_جزء` | `dateformat.NamedTimezeonePart.format_part` | دالة |
| `داتيفورمات_ناميد_تيميزيون_جزء_فيكسوب_بارسيد_تيميزون` | `dateformat.NamedTimezeonePart.fixup_parsed_timezone` | دالة |
| `داتيفورمات_ناميد_تيميزيون_جزء_ينستال_سلسلة_هاندليرس` | `dateformat.NamedTimezeonePart.install_chain_handlers` | دالة |
| `داتيفورمات_ويكدي_اسم_جزء` | `dateformat.WeekdayNamePart` | دالة |
| `داتيفورمات_ويكدي_اسم_جزء_فورمات_جزء` | `dateformat.WeekdayNamePart.format_part` | دالة |
| `داتيفورمات_يجنور_جزء` | `dateformat.IgnorePart` | دالة |
| `داتيفورمات_يجنور_جزء_بارسير_ري` | `dateformat.IgnorePart.parser_re` | دالة |
| `داتيفورمات_يجنور_جزء_فورمات_جزء` | `dateformat.IgnorePart.format_part` | دالة |
| `داتيفورمات_يوم_من_شهر_سوفيكس_جزء` | `dateformat.DayOfMonthSuffixPart` | دالة |
| `داتيفورمات_يوم_من_شهر_سوفيكس_جزء_أضف_فورمات_كونتيكست` | `dateformat.DayOfMonthSuffixPart.add_format_context` | دالة |
| `داتيفورمات_يوم_من_شهر_سوفيكس_جزء_فورمات_جزء` | `dateformat.DayOfMonthSuffixPart.format_part` | دالة |
| `داتيفورمات_يوم_من_شهر_سوفيكس_جزء_ينستال_سلسلة_هاندليرس` | `dateformat.DayOfMonthSuffixPart.install_chain_handlers` | دالة |
| `داتيفورمات_HAVE_PYTZ` | `dateformat.HAVE_PYTZ` | ثابت |
| `داتيفورمات_RE_00_TO_12` | `dateformat.RE_00_TO_12` | ثابت |
| `داتيفورمات_RE_00_TO_31` | `dateformat.RE_00_TO_31` | ثابت |
| `داتيفورمات_RE_0_TO_12` | `dateformat.RE_0_TO_12` | ثابت |
| `داتيفورمات_RE_0_TO_24` | `dateformat.RE_0_TO_24` | ثابت |
| `داتيفورمات_RE_0_TO_31` | `dateformat.RE_0_TO_31` | ثابت |
| `داتيفورمات_RE_0_TO_60` | `dateformat.RE_0_TO_60` | ثابت |
| `داتيفورمات_ام_بم_جزء_RE` | `dateformat.AmPmPart.RE` | ثابت |
| `داتيفورمات_تاريخ_فورمات_جزء_VALUE_مطابقات_DATE_كومبونينت_INT` | `dateformat.DateFormatPart.VALUE_MATCHES_DATE_COMPONENT_INT` | ثابت |
| `داتيفورمات_تاريخ_فورمات_جزء_بارسير_RE_يحتوي_GROUP` | `dateformat.DateFormatPart.PARSER_RE_CONTAINS_GROUP` | ثابت |
| `داتيفورمات_ثوانٍ_IN_DAY` | `dateformat.SECONDS_IN_DAY` | ثابت |
| `داتيفورمات_ثوانٍ_IN_HOUR` | `dateformat.SECONDS_IN_HOUR` | ثابت |
| `داتيفورمات_ثوانٍ_IN_دقيقة` | `dateformat.SECONDS_IN_MINUTE` | ثابت |
| `داتيفورمات_سيمبل_جزء_VALUE_مطابقات_DATE_كومبونينت_INT` | `dateformat.SimplePart.VALUE_MATCHES_DATE_COMPONENT_INT` | ثابت |
| `داتيفورمات_شهر_اسم_جزء_VALUE_مطابقات_DATE_كومبونينت_INT` | `dateformat.MonthNamePart.VALUE_MATCHES_DATE_COMPONENT_INT` | ثابت |
| `داتيفورمات_شورت_سنة_جزء_VALUE_مطابقات_DATE_كومبونينت_INT` | `dateformat.ShortYearPart.VALUE_MATCHES_DATE_COMPONENT_INT` | ثابت |
| `داتيفورمات_ناميد_تيميزيون_جزء_FULL_TZ_NAME_RE` | `dateformat.NamedTimezeonePart.FULL_TZ_NAME_RE` | ثابت |
| `داتيفورمات_ناميد_تيميزيون_جزء_RE` | `dateformat.NamedTimezeonePart.RE` | ثابت |
| `داتيفورمات_ناميد_تيميزيون_جزء_SHORT_TZ_NAME_RE` | `dateformat.NamedTimezeonePart.SHORT_TZ_NAME_RE` | ثابت |
| `داتيفورمات_يجنور_جزء_بارسير_RE_يحتوي_GROUP` | `dateformat.IgnorePart.PARSER_RE_CONTAINS_GROUP` | ثابت |
| `داتيفورمات_يسوفورمات_BASIC_DATE` | `dateformat.ISOFORMAT_BASIC_DATE` | ثابت |
| `داتيفورمات_يسوفورمات_BASIC_TIME` | `dateformat.ISOFORMAT_BASIC_TIME` | ثابت |
| `داتيفورمات_يسوفورمات_DATE` | `dateformat.ISOFORMAT_DATE` | ثابت |
| `داتيفورمات_يسوفورمات_TIME` | `dateformat.ISOFORMAT_TIME` | ثابت |
| `داتيفورمات_يسوفورمات_تاريخ_ووقت` | `dateformat.ISOFORMAT_DATETIME` | ثابت |
