"""مولّد تلقائياً — مكتبة typed_argument_parser لـ APL.

مكتبة tap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TYPED_ARGUMENT_PARSER_FUNCS = {
    "تاب_تاب_تاب": "tap.tap.Tap",
    "تاب_تاب_تاب_أضف_ارجومينت": "tap.tap.Tap.add_argument",
    "تاب_تاب_تاب_أضف_سوبارسير": "tap.tap.Tap.add_subparser",
    "تاب_تاب_تاب_أضف_سوبارسيرس": "tap.tap.Tap.add_subparsers",
    "تاب_تاب_تاب_اس_قاموس": "tap.tap.Tap.as_dict",
    "تاب_تاب_تاب_بارس_ارجس": "tap.tap.Tap.parse_args",
    "تاب_تاب_تاب_بروسيس_ارجس": "tap.tap.Tap.process_args",
    "تاب_تاب_تاب_جلب_ريبرودوسيبيليتي_معلومات": "tap.tap.Tap.get_reproducibility_info",
    "تاب_تاب_تاب_حمّل": "tap.tap.Tap.load",
    "تاب_تاب_تاب_ساف": "tap.tap.Tap.save",
    "تاب_تاب_تاب_فروم_قاموس": "tap.tap.Tap.from_dict",
    "تاب_تاب_تاب_كونفيجور": "tap.tap.Tap.configure",
    "تاب_وتيلس_اس_بيثون_وبجيكت": "tap.utils.as_python_object",
    "تاب_وتيلس_بولين_نوع": "tap.utils.boolean_type",
    "تاب_وتيلس_تشيك_اوتبوت": "tap.utils.check_output",
    "تاب_وتيلس_توكينيز_ساورك": "tap.utils.tokenize_source",
    "تاب_وتيلس_جلب_ارجومينت_اسم": "tap.utils.get_argument_name",
    "تاب_وتيلس_جلب_ديست": "tap.utils.get_dest",
    "تاب_وتيلس_جلب_سوبسيكوينت_اسيجن_أسطر": "tap.utils.get_subsequent_assign_lines",
    "تاب_وتيلس_جلب_كلاس_فاريابليس": "tap.utils.get_class_variables",
    "تاب_وتيلس_جلب_كلاس_كولومن": "tap.utils.get_class_column",
    "تاب_وتيلس_جلب_ليتيرالس": "tap.utils.get_literals",
    "تاب_وتيلس_جلب_وريجين": "tap.utils.get_origin",
    "تاب_وتيلس_جيت_معلومات": "tap.utils.GitInfo",
    "تاب_وتيلس_جيت_معلومات_جلب_جيت_روت": "tap.utils.GitInfo.get_git_root",
    "تاب_وتيلس_جيت_معلومات_جلب_جيت_فيرسيون": "tap.utils.GitInfo.get_git_version",
    "تاب_وتيلس_جيت_معلومات_جلب_جيت_هاش": "tap.utils.GitInfo.get_git_hash",
    "تاب_وتيلس_جيت_معلومات_جلب_جيت_ورل": "tap.utils.GitInfo.get_git_url",
    "تاب_وتيلس_جيت_معلومات_يملك_جيت": "tap.utils.GitInfo.has_git",
    "تاب_وتيلس_جيت_معلومات_يملك_ونكوميتيد_تشانجيس": "tap.utils.GitInfo.has_uncommitted_changes",
    "تاب_وتيلس_ديفين_بيثون_وبجيكت_ينكودير": "tap.utils.define_python_object_encoder",
    "تاب_وتيلس_ساورك_سطر_إلى_توكينس": "tap.utils.source_line_to_tokens",
    "تاب_وتيلس_صف_نوع_ينفورسير": "tap.utils.TupleTypeEnforcer",
    "تاب_وتيلس_موك_صف": "tap.utils.MockTuple",
    "تاب_وتيلس_نوع_إلى_نص": "tap.utils.type_to_str",
    "تاب_وتيلس_هل_بوسيتيونال_ارج": "tap.utils.is_positional_arg",
    "تاب_وتيلس_هل_خيار_ارج": "tap.utils.is_option_arg",
    "تاب_وتيلس_هل_ليتيرال_نوع": "tap.utils.is_literal_type",
    "تاب_وتيلس_ونبيكلابل_وبجيكت": "tap.utils.UnpicklableObject",
    "تاب_وتيلس_ينفورك_ريبرودوسيبيليتي": "tap.utils.enforce_reproducibility",
}

TYPED_ARGUMENT_PARSER_CONSTS = {
    "تاب_وتيلس_NO_تشانجيس_ستاتوس": "tap.utils.NO_CHANGES_STATUS",
}

IMPORT_MODULES = ['tap', 'tap.tap', 'tap.tapify', 'tap.utils']
IMPORT_CHECK = r"(?<![\w.])(?:tap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TYPED_ARGUMENT_PARSER_HELP = [
    "# typed_argument_parser - مكتبة tap للغة APL",
]

_TYPED_ARGUMENT_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _typed_argument_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TYPED_ARGUMENT_PARSER_CONSTS:
        return TYPED_ARGUMENT_PARSER_CONSTS[word]
    if word in TYPED_ARGUMENT_PARSER_FUNCS:
        return TYPED_ARGUMENT_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TYPED_ARGUMENT_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TYPED_ARGUMENT_PARSER_TOKEN.sub(_typed_argument_parser_replace, text)
