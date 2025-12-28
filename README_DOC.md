# مستندسازی تغییرات و رفع خطاها (برای یادگیری)

این فایل یک راهنمای قدم‌به‌قدم و مستندسازی فارسی از تغییراتی است که روی این پروژه انجام شد تا اسکریپت `train.py` اجرا شود. هدف این فایل آموزش نحوهٔ مستندسازی (Documenting) خطاها، تحلیل آن‌ها و راه‌حل‌هایی است که اعمال شد.

---

## 1) هدف
- ضبط همهٔ خطاهای مواجه‌شده، علت‌های احتمالی و راه‌حل‌هایی که انجام شد به زبان فارسی تا شما بتوانید روش مستندسازی را یاد بگیرید.

## 2) خلاصهٔ اقدامات انجام‌شده
- ساخت یک virtual environment (`venv`) در ریشهٔ پروژه و نصب وابستگی‌ها.
- نصب `tensorflow` داخل `venv` و همگام‌سازی نسخهٔ `numpy`.
- اصلاح واردکردن (imports) برای تطابق با ساختار پکیجی پروژه و با `tensorflow.keras`.
- ایجاد یک دیتاست آزمایشی کوچک در `datasets/` تا تابع `flow_from_directory` با خطا مواجه نشود.

## 3) لیست خطاها، علت و رفع (به ترتیب رخداد)

### خطا A — ModuleNotFoundError: No module named 'tensorflow'
- شرح: هنگام اجرای `src/train.py`، اولین خطا مرتبط با عدم وجود پکیج `tensorflow` در محیط اجرا بود.
- علت: محیط مجازی پروژه (`venv`) وجود نداشت یا فعال نبود و Python سیستم فاقد `tensorflow` بود.
- رفع:
  1. ساخت و فعال‌سازی venv:

```powershell
python -m venv venv
& .\venv\Scripts\Activate.ps1
```

  2. نصب TensorFlow داخل venv:

```powershell
python -m pip install --upgrade pip setuptools wheel
python -m pip install --upgrade tensorflow
```

  پس از نصب، با دستور `python -c "import tensorflow as tf; print(tf.__version__)"` بررسی شد که `tensorflow` قابل import است.

### خطا B — خطاهای مرتبط با NumPy (A module compiled using NumPy 1.x cannot be run in NumPy 2.x)
- شرح: در زمان import بسته‌های باینری‌شده مثل `opencv` یا `matplotlib` پیغام ناسازگاری با NumPy 2.x ظاهر شد.
- علت: برخی وابستگی‌ها هنوز با NumPy 2.x سازگار نبودند و به نسخهٔ 1.x وابسته بودند.
- رفع: نصب مجدد NumPy نسخهٔ 1.x داخل venv:

```powershell
python -m pip install 'numpy<2' --force-reinstall
```

این کار باعث شد ماژول‌های کامپایل‌شده که با NumPy 1.x ساخته شده‌اند، بدرستی اجرا شوند.

### خطا C — ImportError: cannot import name 'ImageDataGenerator' from 'keras.preprocessing.image'
- شرح: برخی فایل‌ها از `keras.preprocessing.image.ImageDataGenerator` استفاده می‌کردند و import خطا می‌داد.
- علت: در محیط‌هایی که `tensorflow` نصب است، بهتر است از `tensorflow.keras` استفاده شود تا از ناسازگاری بین بستهٔ جداگانهٔ `keras` و `tensorflow` جلوگیری شود.
- رفع: اصلاح imports به `tensorflow.keras` در فایل‌های مرتبط:
  - `src/train.py`
  - `src/data/feature_extractor.py`
  - همچنین در `src/models/conv_base.py`، VGG16 از `tensorflow.keras.applications.vgg16` ایمپورت شد.

مثال (قبل و بعد):

```python
# قبل
from keras.preprocessing.image import ImageDataGenerator

# بعد
from tensorflow.keras.preprocessing.image import ImageDataGenerator
```

### خطا D — ModuleNotFoundError: No module named 'configs' و No module named 'data'
- شرح: هنگام اجرای اسکریپت به‌صورت فایل (`python src\train.py`) پایتون پکیج‌های محلی مثل `configs` و `data` را پیدا نکرد.
- علت: اجرای فایل مستقیماً باعث می‌شد که مسیرهای پکیجی (`src` به عنوان بسته) روی sys.path نباشند.
- رفع:
  - دو راهکار:
    1. اجرای پروژه به‌صورت ماژول از ریشهٔ پروژه:

```powershell
Set-Location 'C:\Users\hami-3\Desktop\AI based'
& .\venv\Scripts\Activate.ps1
python -m src.train
```

    2. یا استفاده از importهای نسبی (package-relative) داخل فایل‌ها تا هنگام اجرای ماژولی مشکلات حل شوند. تغییراتی که انجام شد:
      - `src/train.py`: `from data.feature_extractor import extract_features` → `from .data.feature_extractor import extract_features`
      - `src/data/feature_extractor.py`: `from models.conv_base import conv_base` → `from ..models.conv_base import conv_base`

> نکتهٔ پراکتیکی: بهترین روش برای پروژه‌های چندماژوله، اجرای آن‌ها به‌صورت ماژول (python -m) است که پایتون ریشهٔ بسته را درست تنظیم می‌کند.

### خطا E — FileNotFoundError: 'datasets\\train'
- شرح: پس از رفع مشکلات import، تابع `flow_from_directory` تلاش می‌کرد پوشهٔ `datasets/train` را فهرست کند ولی پوشه وجود نداشت.
- علت: دیتاست واقعی پروژه در مسیر پیش‌فرض موجود نبود.
- رفع: ایجاد یک دیتاست آزمایشی کوچک اتوماتیک (سه تصویر در هر کلاس) در ساختار مورد انتظار:

```
datasets/
  train/
    hijab/
    no_hijab/
  validation/
    hijab/
    no_hijab/
```

و اسکریپتی که برای ساخت تصاویر نمونه اجرا شد (PIL استفاده‌شده).

## 4) فایل‌هایی که ویرایش شدند (با توضیح کوتاه)
- `src/train.py`
  - اصلاح import به `from .data.feature_extractor import extract_features`
  - اصلاح importهای Keras → `tensorflow.keras`

- `src/data/feature_extractor.py`
  - استفاده از `from tensorflow.keras.preprocessing.image import ImageDataGenerator`
  - import نسبی `from ..models.conv_base import conv_base`

- `src/models/conv_base.py`
  - ایمپورت VGG16 از `tensorflow.keras.applications.vgg16`

- `README_DOC.md` (این فایل) ایجاد شد برای مستندسازی آموزشی.

## 5) دستورات کلیدی که اجرا شد (تکرارپذیر)

```powershell
Set-Location 'C:\Users\hami-3\Desktop\AI based'
python -m venv venv
& .\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
python -m pip install --upgrade tensorflow
python -m pip install 'numpy<2' --force-reinstall

# اجرای ماژولی (پیشنهادی)
python -m src.train
```

برای ساخت دیتاست کوچک آزمایشی (که من اجرا کردم):

```powershell
# یک اسکریپت پایتون ساده ساختیم که چند تصویر رنگی ایجاد کند و در مسیر datasets/... ذخیره کند
```

## 6) نکات آموزشی برای نوشتن مستندات (Documenting)
- هنگام مستندسازی برای هر خطا موارد زیر را بنویسید:
  1. پیام خطا (کپی از ترمینال)
  2. مکان فایل/سطر مرتبط
  3. تحلیل علت (کوتاه و دقیق)
  4. راه‌حل پیشنهادی و اعمال‌شده (دستورها یا تغییرات کد)
  5. نتیجه پس از اعمال تغییر

- از بخش‌بندی (Headings) و فهرست‌های شماره‌گذاری‌شده استفاده کنید تا خواندن آسان شود.
- همیشه دستورات قابل بازتولید (یا اسکریپت‌های مورد نیاز) را بنویسید تا هر کس بتواند مراحل را تکرار کند.

## 7) وضعیت فعلی پروژه پس از تغییرات
- محیط مجازی ساخته و `tensorflow` نصب شده است.
- importها به `tensorflow.keras` تغییر کرده‌اند.
- ارورهای مربوط به NumPy، Keras و imports برطرف شده‌اند.
- یک دیتاست نمونه ایجاد شد تا `flow_from_directory` قابل اجرا باشد.
- اگر دیتاست واقعی دارید، آن را در `datasets/train` و `datasets/validation` قرار دهید یا `configs/config.py` را برای مقادیر کوچک و تست تغییر دهید.

## 8) اگر می‌خواهید ادامه دهم
- می‌توانم `configs/config.py` را برای اجرای آزمایشی کوتاه (مثلاً `NUMBER_TRAINING_IMAGES = 6`) تغییر دهم و سپس `python -m src.train` را اجرا کنم و خروجی کامل را گزارش دهم.
- اگر مایلید خودتان مستند بنویسید، این فایل را به‌عنوان الگو استفاده کنید؛ می‌توانم آن را بازبینی و نکات بهبودی را مشخص کنم.

---
موفق باشید — اگر بخواهید من می‌توانم همین حالا `configs/config.py` را تغییر دهم و اجرای کامل را انجام دهم؛ بگویید "ادامه بده".


