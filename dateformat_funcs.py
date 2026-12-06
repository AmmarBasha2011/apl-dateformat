"""مولّد تلقائياً — مكتبة dateformat لـ APL.

مكتبة dateformat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dateformat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATEFORMAT_FUNCS = {
    "داتيفورمات_UTC_وفسيت_جزء": "dateformat.UTCOffsetPart",
    "داتيفورمات_UTC_وفسيت_جزء_أضف_فورمات_كونتيكست": "dateformat.UTCOffsetPart.add_format_context",
    "داتيفورمات_UTC_وفسيت_جزء_جوت_قيمة": "dateformat.UTCOffsetPart.got_value",
    "داتيفورمات_UTC_وفسيت_جزء_فورمات_جزء": "dateformat.UTCOffsetPart.format_part",
    "داتيفورمات_UTC_وفسيت_جزء_ينستال_سلسلة_هاندليرس": "dateformat.UTCOffsetPart.install_chain_handlers",
    "داتيفورمات_ام_بم_جزء": "dateformat.AmPmPart",
    "داتيفورمات_ام_بم_جزء_بريبار_بارس_كونتيكست": "dateformat.AmPmPart.prepare_parse_context",
    "داتيفورمات_ام_بم_جزء_جوت_قيمة": "dateformat.AmPmPart.got_value",
    "داتيفورمات_ام_بم_جزء_فورمات_جزء": "dateformat.AmPmPart.format_part",
    "داتيفورمات_ام_بم_جزء_ينستال_سلسلة_هاندليرس": "dateformat.AmPmPart.install_chain_handlers",
    "داتيفورمات_تاريخ_فورمات": "dateformat.DateFormat",
    "داتيفورمات_تاريخ_فورمات_بارس": "dateformat.DateFormat.parse",
    "داتيفورمات_تاريخ_فورمات_جزء": "dateformat.DateFormatPart",
    "داتيفورمات_تاريخ_فورمات_جزء_بارسير_ري": "dateformat.DateFormatPart.parser_re",
    "داتيفورمات_تاريخ_فورمات_جزء_فورمات_جزء": "dateformat.DateFormatPart.format_part",
    "داتيفورمات_تاريخ_فورمات_جزء_قسّم_سبيك": "dateformat.DateFormatPart.partition_spec",
    "داتيفورمات_تاريخ_فورمات_جزء_ينستال_سلسلة_هاندليرس": "dateformat.DateFormatPart.install_chain_handlers",
    "داتيفورمات_تاريخ_فورمات_فورمات": "dateformat.DateFormat.format",
    "داتيفورمات_تاريخ_فورمات_مطابقات_فورمات": "dateformat.DateFormat.matches_format",
    "داتيفورمات_تيميستامب_جزء": "dateformat.TimestampPart",
    "داتيفورمات_تيميستامب_جزء_جوت_قيمة": "dateformat.TimestampPart.got_value",
    "داتيفورمات_تيميستامب_جزء_فورمات_جزء": "dateformat.TimestampPart.format_part",
    "داتيفورمات_ساعة_جزء": "dateformat.HourPart",
    "داتيفورمات_ساعة_جزء_بارسير_ري": "dateformat.HourPart.parser_re",
    "داتيفورمات_ساعة_جزء_فورمات_جزء": "dateformat.HourPart.format_part",
    "داتيفورمات_سيمبل_جزء": "dateformat.SimplePart",
    "داتيفورمات_سيمبل_جزء_فورمات_جزء": "dateformat.SimplePart.format_part",
    "داتيفورمات_شهر_اسم_جزء": "dateformat.MonthNamePart",
    "داتيفورمات_شهر_اسم_جزء_جوت_قيمة": "dateformat.MonthNamePart.got_value",
    "داتيفورمات_شهر_اسم_جزء_فورمات_جزء": "dateformat.MonthNamePart.format_part",
    "داتيفورمات_شورت_سنة_جزء": "dateformat.ShortYearPart",
    "داتيفورمات_شورت_سنة_جزء_جوت_قيمة": "dateformat.ShortYearPart.got_value",
    "داتيفورمات_شورت_سنة_جزء_فورمات_جزء": "dateformat.ShortYearPart.format_part",
    "داتيفورمات_شورت_شهر_اسم_جزء": "dateformat.ShortMonthNamePart",
    "داتيفورمات_شورت_شهر_اسم_جزء_فورمات_جزء": "dateformat.ShortMonthNamePart.format_part",
    "داتيفورمات_شورت_ويكدي_اسم_جزء": "dateformat.ShortWeekdayNamePart",
    "داتيفورمات_شورت_ويكدي_اسم_جزء_فورمات_جزء": "dateformat.ShortWeekdayNamePart.format_part",
    "داتيفورمات_كسري_ثانية": "dateformat.FractionalSecond",
    "داتيفورمات_كسري_ثانية_جوت_قيمة": "dateformat.FractionalSecond.got_value",
    "داتيفورمات_كسري_ثانية_فورمات_جزء": "dateformat.FractionalSecond.format_part",
    "داتيفورمات_ميكروسيكوند_جزء": "dateformat.MicrosecondPart",
    "داتيفورمات_ميكروسيكوند_جزء_جوت_قيمة": "dateformat.MicrosecondPart.got_value",
    "داتيفورمات_ميكروسيكوند_جزء_فورمات_جزء": "dateformat.MicrosecondPart.format_part",
    "داتيفورمات_ناميد_تيميزيون_جزء": "dateformat.NamedTimezeonePart",
    "داتيفورمات_ناميد_تيميزيون_جزء_أضف_فورمات_كونتيكست": "dateformat.NamedTimezeonePart.add_format_context",
    "داتيفورمات_ناميد_تيميزيون_جزء_جوت_قيمة": "dateformat.NamedTimezeonePart.got_value",
    "داتيفورمات_ناميد_تيميزيون_جزء_فورمات_جزء": "dateformat.NamedTimezeonePart.format_part",
    "داتيفورمات_ناميد_تيميزيون_جزء_فيكسوب_بارسيد_تيميزون": "dateformat.NamedTimezeonePart.fixup_parsed_timezone",
    "داتيفورمات_ناميد_تيميزيون_جزء_ينستال_سلسلة_هاندليرس": "dateformat.NamedTimezeonePart.install_chain_handlers",
    "داتيفورمات_ويكدي_اسم_جزء": "dateformat.WeekdayNamePart",
    "داتيفورمات_ويكدي_اسم_جزء_فورمات_جزء": "dateformat.WeekdayNamePart.format_part",
    "داتيفورمات_يجنور_جزء": "dateformat.IgnorePart",
    "داتيفورمات_يجنور_جزء_بارسير_ري": "dateformat.IgnorePart.parser_re",
    "داتيفورمات_يجنور_جزء_فورمات_جزء": "dateformat.IgnorePart.format_part",
    "داتيفورمات_يوم_من_شهر_سوفيكس_جزء": "dateformat.DayOfMonthSuffixPart",
    "داتيفورمات_يوم_من_شهر_سوفيكس_جزء_أضف_فورمات_كونتيكست": "dateformat.DayOfMonthSuffixPart.add_format_context",
    "داتيفورمات_يوم_من_شهر_سوفيكس_جزء_فورمات_جزء": "dateformat.DayOfMonthSuffixPart.format_part",
    "داتيفورمات_يوم_من_شهر_سوفيكس_جزء_ينستال_سلسلة_هاندليرس": "dateformat.DayOfMonthSuffixPart.install_chain_handlers",
}

DATEFORMAT_CONSTS = {
    "داتيفورمات_HAVE_PYTZ": "dateformat.HAVE_PYTZ",
    "داتيفورمات_RE_00_TO_12": "dateformat.RE_00_TO_12",
    "داتيفورمات_RE_00_TO_31": "dateformat.RE_00_TO_31",
    "داتيفورمات_RE_0_TO_12": "dateformat.RE_0_TO_12",
    "داتيفورمات_RE_0_TO_24": "dateformat.RE_0_TO_24",
    "داتيفورمات_RE_0_TO_31": "dateformat.RE_0_TO_31",
    "داتيفورمات_RE_0_TO_60": "dateformat.RE_0_TO_60",
    "داتيفورمات_ام_بم_جزء_RE": "dateformat.AmPmPart.RE",
    "داتيفورمات_تاريخ_فورمات_جزء_VALUE_مطابقات_DATE_كومبونينت_INT": "dateformat.DateFormatPart.VALUE_MATCHES_DATE_COMPONENT_INT",
    "داتيفورمات_تاريخ_فورمات_جزء_بارسير_RE_يحتوي_GROUP": "dateformat.DateFormatPart.PARSER_RE_CONTAINS_GROUP",
    "داتيفورمات_ثوانٍ_IN_DAY": "dateformat.SECONDS_IN_DAY",
    "داتيفورمات_ثوانٍ_IN_HOUR": "dateformat.SECONDS_IN_HOUR",
    "داتيفورمات_ثوانٍ_IN_دقيقة": "dateformat.SECONDS_IN_MINUTE",
    "داتيفورمات_سيمبل_جزء_VALUE_مطابقات_DATE_كومبونينت_INT": "dateformat.SimplePart.VALUE_MATCHES_DATE_COMPONENT_INT",
    "داتيفورمات_شهر_اسم_جزء_VALUE_مطابقات_DATE_كومبونينت_INT": "dateformat.MonthNamePart.VALUE_MATCHES_DATE_COMPONENT_INT",
    "داتيفورمات_شورت_سنة_جزء_VALUE_مطابقات_DATE_كومبونينت_INT": "dateformat.ShortYearPart.VALUE_MATCHES_DATE_COMPONENT_INT",
    "داتيفورمات_ناميد_تيميزيون_جزء_FULL_TZ_NAME_RE": "dateformat.NamedTimezeonePart.FULL_TZ_NAME_RE",
    "داتيفورمات_ناميد_تيميزيون_جزء_RE": "dateformat.NamedTimezeonePart.RE",
    "داتيفورمات_ناميد_تيميزيون_جزء_SHORT_TZ_NAME_RE": "dateformat.NamedTimezeonePart.SHORT_TZ_NAME_RE",
    "داتيفورمات_يجنور_جزء_بارسير_RE_يحتوي_GROUP": "dateformat.IgnorePart.PARSER_RE_CONTAINS_GROUP",
    "داتيفورمات_يسوفورمات_BASIC_DATE": "dateformat.ISOFORMAT_BASIC_DATE",
    "داتيفورمات_يسوفورمات_BASIC_TIME": "dateformat.ISOFORMAT_BASIC_TIME",
    "داتيفورمات_يسوفورمات_DATE": "dateformat.ISOFORMAT_DATE",
    "داتيفورمات_يسوفورمات_TIME": "dateformat.ISOFORMAT_TIME",
    "داتيفورمات_يسوفورمات_تاريخ_ووقت": "dateformat.ISOFORMAT_DATETIME",
}

IMPORT_MODULES = ['dateformat']
IMPORT_CHECK = r"(?<![\w.])(?:dateformat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATEFORMAT_HELP = [
    "# dateformat - مكتبة dateformat للغة APL",
]

_DATEFORMAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dateformat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATEFORMAT_CONSTS:
        return DATEFORMAT_CONSTS[word]
    if word in DATEFORMAT_FUNCS:
        return DATEFORMAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATEFORMAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATEFORMAT_TOKEN.sub(_dateformat_replace, text)
