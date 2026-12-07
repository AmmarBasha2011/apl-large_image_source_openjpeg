"""مولّد تلقائياً — مكتبة large_image_source_openjpeg لـ APL.

مكتبة large_image_source_openjpeg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية large_image_source_openjpeg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LARGE_IMAGE_SOURCE_OPENJPEG_FUNCS = {
    "لارج_يماج_ساورك_وبينجبيج_افتح": "large_image_source_openjpeg.open",
    "لارج_يماج_ساورك_وبينجبيج_كان_اقرأ": "large_image_source_openjpeg.canRead",
    "لارج_يماج_ساورك_وبينجبيج_وبينجبيج_ملف_تيل_ساورك": "large_image_source_openjpeg.OpenjpegFileTileSource",
    "لارج_يماج_ساورك_وبينجبيج_وبينجبيج_ملف_تيل_ساورك_جلب_اسوسياتيد_يماجيس_قائمة": "large_image_source_openjpeg.OpenjpegFileTileSource.getAssociatedImagesList",
    "لارج_يماج_ساورك_وبينجبيج_وبينجبيج_ملف_تيل_ساورك_جلب_تيل": "large_image_source_openjpeg.OpenjpegFileTileSource.getTile",
    "لارج_يماج_ساورك_وبينجبيج_وبينجبيج_ملف_تيل_ساورك_جلب_ناتيف_ماجنيفيكاتيون": "large_image_source_openjpeg.OpenjpegFileTileSource.getNativeMagnification",
    "لارج_يماج_ساورك_وبينجبيج_وبينجبيج_ملف_تيل_ساورك_جلب_ينتيرنال_ميتاداتا": "large_image_source_openjpeg.OpenjpegFileTileSource.getInternalMetadata",
}

LARGE_IMAGE_SOURCE_OPENJPEG_CONSTS = {
    "لارج_يماج_ساورك_وبينجبيج_TILE_فورمات_NUMPY": "large_image_source_openjpeg.TILE_FORMAT_NUMPY",
}

IMPORT_MODULES = ['large_image_source_openjpeg']
IMPORT_CHECK = r"(?<![\w.])(?:large_image_source_openjpeg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LARGE_IMAGE_SOURCE_OPENJPEG_HELP = [
    "# large_image_source_openjpeg - مكتبة large_image_source_openjpeg للغة APL",
]

_LARGE_IMAGE_SOURCE_OPENJPEG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _large_image_source_openjpeg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LARGE_IMAGE_SOURCE_OPENJPEG_CONSTS:
        return LARGE_IMAGE_SOURCE_OPENJPEG_CONSTS[word]
    if word in LARGE_IMAGE_SOURCE_OPENJPEG_FUNCS:
        return LARGE_IMAGE_SOURCE_OPENJPEG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LARGE_IMAGE_SOURCE_OPENJPEG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LARGE_IMAGE_SOURCE_OPENJPEG_TOKEN.sub(_large_image_source_openjpeg_replace, text)
