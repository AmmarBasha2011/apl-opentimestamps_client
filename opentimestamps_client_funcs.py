"""مولّد تلقائياً — مكتبة opentimestamps_client لـ APL.

مكتبة otsclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية otsclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENTIMESTAMPS_CLIENT_FUNCS = {
    "وتسكلينت_ارجس_بارس_وتس_ارجس": "otsclient.args.parse_ots_args",
    "وتسكلينت_ارجس_ماك_كومون_خيارات_ارج_بارسير": "otsclient.args.make_common_options_arg_parser",
    "وتسكلينت_ارجس_هاندل_كومون_خيارات": "otsclient.args.handle_common_options",
    "وتسكلينت_جيت_اكتب_اسي_ارموريد": "otsclient.git.write_ascii_armored",
    "وتسكلينت_جيت_جبج_غلاف_مين": "otsclient.git_gpg_wrapper.main",
    "وتسكلينت_جيت_جد_ستامب_بدء": "otsclient.git.find_stamp_start",
    "وتسكلينت_جيت_ديسيرياليز_اسي_ارموريد_تيميستامب": "otsclient.git.deserialize_ascii_armored_timestamp",
    "وتسكلينت_جيت_هاش_سيجنيد_كوميت": "otsclient.git.hash_signed_commit",
    "وتسكلينت_جيت_يكستراكت_سيج_فروم_جيت_كوميت": "otsclient.git.extract_sig_from_git_commit",
    "وتسكلينت_ذاكرة_مؤقتة_تيميستامب_ذاكرة_مؤقتة": "otsclient.cache.TimestampCache",
    "وتسكلينت_ذاكرة_مؤقتة_تيميستامب_ذاكرة_مؤقتة_ميرج": "otsclient.cache.TimestampCache.merge",
    "وتسكلينت_كمدس_إنشاء_تيميستامب": "otsclient.cmds.create_timestamp",
    "وتسكلينت_كمدس_برون_تري": "otsclient.cmds.prune_tree",
    "وتسكلينت_كمدس_برون_تيميستامب": "otsclient.cmds.prune_timestamp",
    "وتسكلينت_كمدس_برون_كوماند": "otsclient.cmds.prune_command",
    "وتسكلينت_كمدس_تجاهل_اتيستاتيونس": "otsclient.cmds.discard_attestations",
    "وتسكلينت_كمدس_تجاهل_سوبوبتيمال": "otsclient.cmds.discard_suboptimal",
    "وتسكلينت_كمدس_جلب_تيميستامب_ويثين": "otsclient.cmds.get_timestamp_within",
    "وتسكلينت_كمدس_جيت_يكستراكت_كوماند": "otsclient.cmds.git_extract_command",
    "وتسكلينت_كمدس_ريموت_كاليندار": "otsclient.cmds.remote_calendar",
    "وتسكلينت_كمدس_ستامب_كوماند": "otsclient.cmds.stamp_command",
    "وتسكلينت_كمدس_سوبميت_اسينك": "otsclient.cmds.submit_async",
    "وتسكلينت_كمدس_فيريفي_تيميستامب": "otsclient.cmds.verify_timestamp",
    "وتسكلينت_كمدس_فيريفي_كل_اتيستاتيونس": "otsclient.cmds.verify_all_attestations",
    "وتسكلينت_كمدس_فيريفي_كوماند": "otsclient.cmds.verify_command",
    "وتسكلينت_كمدس_معلومات_كوماند": "otsclient.cmds.info_command",
    "وتسكلينت_كمدس_هل_تيميستامب_كومبليت": "otsclient.cmds.is_timestamp_complete",
    "وتسكلينت_كمدس_وبجراد_تيميستامب": "otsclient.cmds.upgrade_timestamp",
    "وتسكلينت_كمدس_وبجراد_كوماند": "otsclient.cmds.upgrade_command",
    "وتسكلينت_وتس_مين": "otsclient.ots.main",
}

OPENTIMESTAMPS_CLIENT_CONSTS = {
    "وتسكلينت_جيت_ASCII_ARMOR_فوتير": "otsclient.git.ASCII_ARMOR_FOOTER",
    "وتسكلينت_جيت_ASCII_ARMOR_هيدير": "otsclient.git.ASCII_ARMOR_HEADER",
    "وتسكلينت_جيت_PGP_ARMOR_فوتير": "otsclient.git.PGP_ARMOR_FOOTER",
    "وتسكلينت_جيت_PGP_ARMOR_هيدير": "otsclient.git.PGP_ARMOR_HEADER",
    "وتسكلينت_كمدس_OP_ريتورن": "otsclient.cmds.OP_RETURN",
}

IMPORT_MODULES = ['otsclient', 'otsclient.args', 'otsclient.cache', 'otsclient.cmds', 'otsclient.git', 'otsclient.git_gpg_wrapper', 'otsclient.ots']
IMPORT_CHECK = r"(?<![\w.])(?:otsclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENTIMESTAMPS_CLIENT_HELP = [
    "# opentimestamps_client - مكتبة otsclient للغة APL",
]

_OPENTIMESTAMPS_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opentimestamps_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENTIMESTAMPS_CLIENT_CONSTS:
        return OPENTIMESTAMPS_CLIENT_CONSTS[word]
    if word in OPENTIMESTAMPS_CLIENT_FUNCS:
        return OPENTIMESTAMPS_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENTIMESTAMPS_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENTIMESTAMPS_CLIENT_TOKEN.sub(_opentimestamps_client_replace, text)
