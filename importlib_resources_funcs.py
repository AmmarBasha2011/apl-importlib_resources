"""مولّد تلقائياً — مكتبة importlib_resources لـ APL.

مكتبة importlib_resources للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية importlib_resources، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMPORTLIB_RESOURCES_FUNCS = {
    "يمبورتليب_ريساورسيس_ابك_ترافيرسابل": "importlib_resources.abc.Traversable",
    "يمبورتليب_ريساورسيس_ابك_ترافيرسابل_افتح": "importlib_resources.abc.Traversable.open",
    "يمبورتليب_ريساورسيس_ابك_ترافيرسابل_اقرأ_بايتات": "importlib_resources.abc.Traversable.read_bytes",
    "يمبورتليب_ريساورسيس_ابك_ترافيرسابل_اقرأ_نص": "importlib_resources.abc.Traversable.read_text",
    "يمبورتليب_ريساورسيس_ابك_ترافيرسابل_جوينباث": "importlib_resources.abc.Traversable.joinpath",
    "يمبورتليب_ريساورسيس_ابك_ترافيرسابل_ريساورسيس": "importlib_resources.abc.TraversableResources",
    "يمبورتليب_ريساورسيس_ابك_ترافيرسابل_ريساورسيس_افتح_ريساورك": "importlib_resources.abc.TraversableResources.open_resource",
    "يمبورتليب_ريساورسيس_ابك_ترافيرسابل_ريساورسيس_ريساورك_مسار": "importlib_resources.abc.TraversableResources.resource_path",
    "يمبورتليب_ريساورسيس_ابك_ترافيرسابل_ريساورسيس_فيليس": "importlib_resources.abc.TraversableResources.files",
    "يمبورتليب_ريساورسيس_ابك_ترافيرسابل_ريساورسيس_كونتينتس": "importlib_resources.abc.TraversableResources.contents",
    "يمبورتليب_ريساورسيس_ابك_ترافيرسابل_ريساورسيس_هل_ريساورك": "importlib_resources.abc.TraversableResources.is_resource",
    "يمبورتليب_ريساورسيس_ابك_ترافيرسابل_هل_دير": "importlib_resources.abc.Traversable.is_dir",
    "يمبورتليب_ريساورسيس_ابك_ترافيرسابل_هل_ملف": "importlib_resources.abc.Traversable.is_file",
    "يمبورتليب_ريساورسيس_ابك_ترافيرسابل_يتيردير": "importlib_resources.abc.Traversable.iterdir",
    "يمبورتليب_ريساورسيس_ابك_ترافيرسال_خطأ": "importlib_resources.abc.TraversalError",
    "يمبورتليب_ريساورسيس_ابك_ريساورك_ريدير": "importlib_resources.abc.ResourceReader",
    "يمبورتليب_ريساورسيس_ابك_ريساورك_ريدير_افتح_ريساورك": "importlib_resources.abc.ResourceReader.open_resource",
    "يمبورتليب_ريساورسيس_ابك_ريساورك_ريدير_ريساورك_مسار": "importlib_resources.abc.ResourceReader.resource_path",
    "يمبورتليب_ريساورسيس_ابك_ريساورك_ريدير_كونتينتس": "importlib_resources.abc.ResourceReader.contents",
    "يمبورتليب_ريساورسيس_ابك_ريساورك_ريدير_هل_ريساورك": "importlib_resources.abc.ResourceReader.is_resource",
    "يمبورتليب_ريساورسيس_ريديرس_احذف_دوبليكاتيس": "importlib_resources.readers.remove_duplicates",
    "يمبورتليب_ريساورسيس_ريديرس_اضمم_ريدير": "importlib_resources.readers.ZipReader",
    "يمبورتليب_ريساورسيس_ريديرس_اضمم_ريدير_افتح_ريساورك": "importlib_resources.readers.ZipReader.open_resource",
    "يمبورتليب_ريساورسيس_ريديرس_اضمم_ريدير_فيليس": "importlib_resources.readers.ZipReader.files",
    "يمبورتليب_ريساورسيس_ريديرس_اضمم_ريدير_هل_ريساورك": "importlib_resources.readers.ZipReader.is_resource",
    "يمبورتليب_ريساورسيس_ريديرس_ملف_ريدير": "importlib_resources.readers.FileReader",
    "يمبورتليب_ريساورسيس_ريديرس_ملف_ريدير_ريساورك_مسار": "importlib_resources.readers.FileReader.resource_path",
    "يمبورتليب_ريساورسيس_ريديرس_ملف_ريدير_فيليس": "importlib_resources.readers.FileReader.files",
    "يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار": "importlib_resources.readers.MultiplexedPath",
    "يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار_افتح": "importlib_resources.readers.MultiplexedPath.open",
    "يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار_اقرأ_بايتات": "importlib_resources.readers.MultiplexedPath.read_bytes",
    "يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار_اقرأ_نص": "importlib_resources.readers.MultiplexedPath.read_text",
    "يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار_جوينباث": "importlib_resources.readers.MultiplexedPath.joinpath",
    "يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار_هل_دير": "importlib_resources.readers.MultiplexedPath.is_dir",
    "يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار_هل_ملف": "importlib_resources.readers.MultiplexedPath.is_file",
    "يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار_يتيردير": "importlib_resources.readers.MultiplexedPath.iterdir",
    "يمبورتليب_ريساورسيس_ريديرس_ناميسباك_ريدير": "importlib_resources.readers.NamespaceReader",
    "يمبورتليب_ريساورسيس_ريديرس_ناميسباك_ريدير_ريساورك_مسار": "importlib_resources.readers.NamespaceReader.resource_path",
    "يمبورتليب_ريساورسيس_ريديرس_ناميسباك_ريدير_فيليس": "importlib_resources.readers.NamespaceReader.files",
    "يمبورتليب_ريساورسيس_سيمبل_ترافيرسابل_ريدير": "importlib_resources.simple.TraversableReader",
    "يمبورتليب_ريساورسيس_سيمبل_ترافيرسابل_ريدير_فيليس": "importlib_resources.simple.TraversableReader.files",
    "يمبورتليب_ريساورسيس_سيمبل_ريساورك_كونتينير": "importlib_resources.simple.ResourceContainer",
    "يمبورتليب_ريساورسيس_سيمبل_ريساورك_كونتينير_افتح": "importlib_resources.simple.ResourceContainer.open",
    "يمبورتليب_ريساورسيس_سيمبل_ريساورك_كونتينير_هل_دير": "importlib_resources.simple.ResourceContainer.is_dir",
    "يمبورتليب_ريساورسيس_سيمبل_ريساورك_كونتينير_هل_ملف": "importlib_resources.simple.ResourceContainer.is_file",
    "يمبورتليب_ريساورسيس_سيمبل_ريساورك_كونتينير_يتيردير": "importlib_resources.simple.ResourceContainer.iterdir",
    "يمبورتليب_ريساورسيس_سيمبل_ريساورك_هاندل": "importlib_resources.simple.ResourceHandle",
    "يمبورتليب_ريساورسيس_سيمبل_ريساورك_هاندل_افتح": "importlib_resources.simple.ResourceHandle.open",
    "يمبورتليب_ريساورسيس_سيمبل_ريساورك_هاندل_جوينباث": "importlib_resources.simple.ResourceHandle.joinpath",
    "يمبورتليب_ريساورسيس_سيمبل_ريساورك_هاندل_هل_دير": "importlib_resources.simple.ResourceHandle.is_dir",
    "يمبورتليب_ريساورسيس_سيمبل_ريساورك_هاندل_هل_ملف": "importlib_resources.simple.ResourceHandle.is_file",
    "يمبورتليب_ريساورسيس_سيمبل_سيمبل_ريدير": "importlib_resources.simple.SimpleReader",
    "يمبورتليب_ريساورسيس_سيمبل_سيمبل_ريدير_افتح_بيناري": "importlib_resources.simple.SimpleReader.open_binary",
    "يمبورتليب_ريساورسيس_سيمبل_سيمبل_ريدير_تشيلدرين": "importlib_resources.simple.SimpleReader.children",
    "يمبورتليب_ريساورسيس_سيمبل_سيمبل_ريدير_ريساورسيس": "importlib_resources.simple.SimpleReader.resources",
    "يمبورتليب_ريساورسيس_فوتور_ادابتيرس_ترافيرسابل_ريساورسيس_لودير": "importlib_resources.future.adapters.TraversableResourcesLoader",
    "يمبورتليب_ريساورسيس_فوتور_ادابتيرس_ترافيرسابل_ريساورسيس_لودير_جلب_ريساورك_ريدير": "importlib_resources.future.adapters.TraversableResourcesLoader.get_resource_reader",
    "يمبورتليب_ريساورسيس_فوتور_ادابتيرس_وراب_سبيك": "importlib_resources.future.adapters.wrap_spec",
}

IMPORTLIB_RESOURCES_CONSTS = {
}

IMPORT_MODULES = ['importlib_resources', 'importlib_resources.abc', 'importlib_resources.future.adapters', 'importlib_resources.readers', 'importlib_resources.simple']
IMPORT_CHECK = r"(?<![\w.])(?:importlib_resources)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMPORTLIB_RESOURCES_HELP = [
    "# importlib_resources - مكتبة importlib_resources للغة APL",
]

_IMPORTLIB_RESOURCES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _importlib_resources_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMPORTLIB_RESOURCES_CONSTS:
        return IMPORTLIB_RESOURCES_CONSTS[word]
    if word in IMPORTLIB_RESOURCES_FUNCS:
        return IMPORTLIB_RESOURCES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMPORTLIB_RESOURCES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMPORTLIB_RESOURCES_TOKEN.sub(_importlib_resources_replace, text)
