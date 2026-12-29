Last updated: 2026-12-10

# مكتبة importlib_resources للغة APL

مكتبة importlib_resources للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `importlib_resources`.

## التثبيت

```
عمار مكتبة تحميل importlib_resources
```

أو من داخل مشروعك:

```apl
استورد importlib_resources
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `importlib_resources`، فلازم تكون متسطبة:

```
pip install importlib_resources
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 58، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يمبورتليب_ريساورسيس_ابك_ترافيرسابل` | `importlib_resources.abc.Traversable` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ترافيرسابل_افتح` | `importlib_resources.abc.Traversable.open` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ترافيرسابل_اقرأ_بايتات` | `importlib_resources.abc.Traversable.read_bytes` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ترافيرسابل_اقرأ_نص` | `importlib_resources.abc.Traversable.read_text` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ترافيرسابل_جوينباث` | `importlib_resources.abc.Traversable.joinpath` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ترافيرسابل_ريساورسيس` | `importlib_resources.abc.TraversableResources` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ترافيرسابل_ريساورسيس_افتح_ريساورك` | `importlib_resources.abc.TraversableResources.open_resource` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ترافيرسابل_ريساورسيس_ريساورك_مسار` | `importlib_resources.abc.TraversableResources.resource_path` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ترافيرسابل_ريساورسيس_فيليس` | `importlib_resources.abc.TraversableResources.files` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ترافيرسابل_ريساورسيس_كونتينتس` | `importlib_resources.abc.TraversableResources.contents` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ترافيرسابل_ريساورسيس_هل_ريساورك` | `importlib_resources.abc.TraversableResources.is_resource` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ترافيرسابل_هل_دير` | `importlib_resources.abc.Traversable.is_dir` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ترافيرسابل_هل_ملف` | `importlib_resources.abc.Traversable.is_file` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ترافيرسابل_يتيردير` | `importlib_resources.abc.Traversable.iterdir` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ترافيرسال_خطأ` | `importlib_resources.abc.TraversalError` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ريساورك_ريدير` | `importlib_resources.abc.ResourceReader` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ريساورك_ريدير_افتح_ريساورك` | `importlib_resources.abc.ResourceReader.open_resource` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ريساورك_ريدير_ريساورك_مسار` | `importlib_resources.abc.ResourceReader.resource_path` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ريساورك_ريدير_كونتينتس` | `importlib_resources.abc.ResourceReader.contents` | دالة |
| `يمبورتليب_ريساورسيس_ابك_ريساورك_ريدير_هل_ريساورك` | `importlib_resources.abc.ResourceReader.is_resource` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_احذف_دوبليكاتيس` | `importlib_resources.readers.remove_duplicates` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_اضمم_ريدير` | `importlib_resources.readers.ZipReader` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_اضمم_ريدير_افتح_ريساورك` | `importlib_resources.readers.ZipReader.open_resource` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_اضمم_ريدير_فيليس` | `importlib_resources.readers.ZipReader.files` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_اضمم_ريدير_هل_ريساورك` | `importlib_resources.readers.ZipReader.is_resource` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_ملف_ريدير` | `importlib_resources.readers.FileReader` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_ملف_ريدير_ريساورك_مسار` | `importlib_resources.readers.FileReader.resource_path` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_ملف_ريدير_فيليس` | `importlib_resources.readers.FileReader.files` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار` | `importlib_resources.readers.MultiplexedPath` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار_افتح` | `importlib_resources.readers.MultiplexedPath.open` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار_اقرأ_بايتات` | `importlib_resources.readers.MultiplexedPath.read_bytes` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار_اقرأ_نص` | `importlib_resources.readers.MultiplexedPath.read_text` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار_جوينباث` | `importlib_resources.readers.MultiplexedPath.joinpath` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار_هل_دير` | `importlib_resources.readers.MultiplexedPath.is_dir` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار_هل_ملف` | `importlib_resources.readers.MultiplexedPath.is_file` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_مولتيبليكسيد_مسار_يتيردير` | `importlib_resources.readers.MultiplexedPath.iterdir` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_ناميسباك_ريدير` | `importlib_resources.readers.NamespaceReader` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_ناميسباك_ريدير_ريساورك_مسار` | `importlib_resources.readers.NamespaceReader.resource_path` | دالة |
| `يمبورتليب_ريساورسيس_ريديرس_ناميسباك_ريدير_فيليس` | `importlib_resources.readers.NamespaceReader.files` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_ترافيرسابل_ريدير` | `importlib_resources.simple.TraversableReader` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_ترافيرسابل_ريدير_فيليس` | `importlib_resources.simple.TraversableReader.files` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_ريساورك_كونتينير` | `importlib_resources.simple.ResourceContainer` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_ريساورك_كونتينير_افتح` | `importlib_resources.simple.ResourceContainer.open` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_ريساورك_كونتينير_هل_دير` | `importlib_resources.simple.ResourceContainer.is_dir` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_ريساورك_كونتينير_هل_ملف` | `importlib_resources.simple.ResourceContainer.is_file` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_ريساورك_كونتينير_يتيردير` | `importlib_resources.simple.ResourceContainer.iterdir` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_ريساورك_هاندل` | `importlib_resources.simple.ResourceHandle` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_ريساورك_هاندل_افتح` | `importlib_resources.simple.ResourceHandle.open` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_ريساورك_هاندل_جوينباث` | `importlib_resources.simple.ResourceHandle.joinpath` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_ريساورك_هاندل_هل_دير` | `importlib_resources.simple.ResourceHandle.is_dir` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_ريساورك_هاندل_هل_ملف` | `importlib_resources.simple.ResourceHandle.is_file` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_سيمبل_ريدير` | `importlib_resources.simple.SimpleReader` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_سيمبل_ريدير_افتح_بيناري` | `importlib_resources.simple.SimpleReader.open_binary` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_سيمبل_ريدير_تشيلدرين` | `importlib_resources.simple.SimpleReader.children` | دالة |
| `يمبورتليب_ريساورسيس_سيمبل_سيمبل_ريدير_ريساورسيس` | `importlib_resources.simple.SimpleReader.resources` | دالة |
| `يمبورتليب_ريساورسيس_فوتور_ادابتيرس_ترافيرسابل_ريساورسيس_لودير` | `importlib_resources.future.adapters.TraversableResourcesLoader` | دالة |
| `يمبورتليب_ريساورسيس_فوتور_ادابتيرس_ترافيرسابل_ريساورسيس_لودير_جلب_ريساورك_ريدير` | `importlib_resources.future.adapters.TraversableResourcesLoader.get_resource_reader` | دالة |
| `يمبورتليب_ريساورسيس_فوتور_ادابتيرس_وراب_سبيك` | `importlib_resources.future.adapters.wrap_spec` | دالة |
