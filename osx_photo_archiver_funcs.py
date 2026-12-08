"""مولّد تلقائياً — مكتبة osx_photo_archiver لـ APL.

مكتبة osx_photo_archiver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية osx_photo_archiver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSX_PHOTO_ARCHIVER_FUNCS = {
    "وسكس_فوتو_ارتشيفير_كلي_فاليدات_تاريخ": "osx_photo_archiver.cli.validate_date",
    "وسكس_فوتو_ارتشيفير_كور_فوتو_ارتشيفير": "osx_photo_archiver.core.PhotoArchiver",
    "وسكس_فوتو_ارتشيفير_كور_فوتو_ارتشيفير_فيريفي_بيرميسيونس": "osx_photo_archiver.core.PhotoArchiver.verify_permissions",
    "وسكس_فوتو_ارتشيفير_كور_فوتو_ارتشيفير_يكسبورت": "osx_photo_archiver.core.PhotoArchiver.export",
    "وسكس_فوتو_ارتشيفير_كور_يكسبورت_إعداد": "osx_photo_archiver.core.ExportConfig",
}

OSX_PHOTO_ARCHIVER_CONSTS = {
}

IMPORT_MODULES = ['osx_photo_archiver', 'osx_photo_archiver.cli', 'osx_photo_archiver.core']
IMPORT_CHECK = r"(?<![\w.])(?:osx_photo_archiver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSX_PHOTO_ARCHIVER_HELP = [
    "# osx_photo_archiver - مكتبة osx_photo_archiver للغة APL",
]

_OSX_PHOTO_ARCHIVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _osx_photo_archiver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSX_PHOTO_ARCHIVER_CONSTS:
        return OSX_PHOTO_ARCHIVER_CONSTS[word]
    if word in OSX_PHOTO_ARCHIVER_FUNCS:
        return OSX_PHOTO_ARCHIVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSX_PHOTO_ARCHIVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSX_PHOTO_ARCHIVER_TOKEN.sub(_osx_photo_archiver_replace, text)
