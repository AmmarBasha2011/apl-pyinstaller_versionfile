"""مولّد تلقائياً — مكتبة pyinstaller_versionfile لـ APL.

مكتبة pyinstaller_versionfile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyinstaller_versionfile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYINSTALLER_VERSIONFILE_FUNCS = {
    "بينستالير_فيرسيونفيل_إنشاء_فيرسيونفيل": "pyinstaller_versionfile.create_versionfile",
    "بينستالير_فيرسيونفيل_إنشاء_فيرسيونفيل_فروم_ديستريبوتيون": "pyinstaller_versionfile.create_versionfile_from_distribution",
    "بينستالير_فيرسيونفيل_إنشاء_فيرسيونفيل_فروم_ينبوت_ملف": "pyinstaller_versionfile.create_versionfile_from_input_file",
    "بينستالير_فيرسيونفيل_ميتاداتا_كوارجس_قاموس": "pyinstaller_versionfile.metadata.KwargsDict",
    "بينستالير_فيرسيونفيل_ميتاداتا_كوارجس_قاموس_ضبط_افتراضي": "pyinstaller_versionfile.metadata.KwargsDict.setdefault",
    "بينستالير_فيرسيونفيل_ميتاداتا_ميتا_بيانات": "pyinstaller_versionfile.metadata.MetaData",
    "بينستالير_فيرسيونفيل_ميتاداتا_ميتا_بيانات_إلى_قاموس": "pyinstaller_versionfile.metadata.MetaData.to_dict",
    "بينستالير_فيرسيونفيل_ميتاداتا_ميتا_بيانات_سانيتيز": "pyinstaller_versionfile.metadata.MetaData.sanitize",
    "بينستالير_فيرسيونفيل_ميتاداتا_ميتا_بيانات_ضبط_فيرسيون": "pyinstaller_versionfile.metadata.MetaData.set_version",
    "بينستالير_فيرسيونفيل_ميتاداتا_ميتا_بيانات_فاليدات": "pyinstaller_versionfile.metadata.MetaData.validate",
    "بينستالير_فيرسيونفيل_ميتاداتا_ميتا_بيانات_فروم_ديستريبوتيون": "pyinstaller_versionfile.metadata.MetaData.from_distribution",
    "بينستالير_فيرسيونفيل_ميتاداتا_ميتا_بيانات_فروم_ملف": "pyinstaller_versionfile.metadata.MetaData.from_file",
    "بينستالير_فيرسيونفيل_ميتاداتا_ميتاداتا_كوارجس": "pyinstaller_versionfile.metadata.MetadataKwargs",
    "بينستالير_فيرسيونفيل_وريتير_وريتير": "pyinstaller_versionfile.writer.Writer",
    "بينستالير_فيرسيونفيل_وريتير_وريتير_ريندير": "pyinstaller_versionfile.writer.Writer.render",
    "بينستالير_فيرسيونفيل_وريتير_وريتير_ساف": "pyinstaller_versionfile.writer.Writer.save",
    "بينستالير_فيرسيونفيل_يكسيبتيونس_فاليداتيون_خطأ": "pyinstaller_versionfile.exceptions.ValidationError",
    "بينستالير_فيرسيونفيل_يكسيبتيونس_وساج_خطأ": "pyinstaller_versionfile.exceptions.UsageError",
    "بينستالير_فيرسيونفيل_يكسيبتيونس_ينبوت_خطأ": "pyinstaller_versionfile.exceptions.InputError",
    "بينستالير_فيرسيونفيل_يكسيبتيونس_ينتيرنال_وساج_خطأ": "pyinstaller_versionfile.exceptions.InternalUsageError",
}

PYINSTALLER_VERSIONFILE_CONSTS = {
    "بينستالير_فيرسيونفيل_وريتير_تيمبلات_FILE": "pyinstaller_versionfile.writer.TEMPLATE_FILE",
    "بينستالير_فيرسيونفيل_يكسيبتيونس_ينتيرنال_وساج_خطأ_ميساج_بريفيكس": "pyinstaller_versionfile.exceptions.InternalUsageError.MESSAGE_PREFIX",
}

IMPORT_MODULES = ['pyinstaller_versionfile', 'pyinstaller_versionfile.exceptions', 'pyinstaller_versionfile.metadata', 'pyinstaller_versionfile.writer']
IMPORT_CHECK = r"(?<![\w.])(?:pyinstaller_versionfile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYINSTALLER_VERSIONFILE_HELP = [
    "# pyinstaller_versionfile - مكتبة pyinstaller_versionfile للغة APL",
]

_PYINSTALLER_VERSIONFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyinstaller_versionfile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYINSTALLER_VERSIONFILE_CONSTS:
        return PYINSTALLER_VERSIONFILE_CONSTS[word]
    if word in PYINSTALLER_VERSIONFILE_FUNCS:
        return PYINSTALLER_VERSIONFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYINSTALLER_VERSIONFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYINSTALLER_VERSIONFILE_TOKEN.sub(_pyinstaller_versionfile_replace, text)
