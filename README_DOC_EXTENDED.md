# مستندسازی کامل‌تر (مثال آموزشی و لاگ‌ها)

این فایل یک نسخهٔ مفصل‌تر از مستندسازی است که برای آموزش نحوهٔ نوشتن documentation فنی و ثبت لاگ‌ها تهیه شده است. هدف این است که شما بتوانید یاد بگیرید چگونه هر باگ را با جزئیات ثبت و رفع کنید تا دیگران نیز بتوانند مراحل را بازتولید کنند.

---

## فهرست مطالب
- مقدمه
- فهرست خطاها (با لاگ واقعی)
- تغییرات کد (قبل/بعد با مثال diff)
- فرمان‌های اجرا (با خروجی نمونه)
- پیشنهادات برای تست محلی
- الگوی ثبت باگ برای استفاده در آینده

## مقدمه
در جریان اجرای `src/train.py`، چند دستهٔ خطا رخ داد که از نصب نبودن پکیج‌ها تا مشکلات import و نبود دیتاست متفاوت بودند. در این سند هر خطا به همراه:
- خروجی (لاگ) که در ترمینال دیده شد،
- محل ظهور خطا (فایل/سطر یا ماژولی که آن را فراخوانی کرد)،
- تحلیل علت،
- و راه‌حل دقیق (دستورات یا تغییرات کد)
به‌صورت مرحله به مرحله ثبت شده است.

## فهرست خطاها با لاگ واقعی و توضیح

1) ModuleNotFoundError: No module named 'tensorflow'

لاگ نمونه:

```
ModuleNotFoundError: No module named 'tensorflow'
```

محل: اجرای اولیه `src/train.py` از ریشه یا از پوشهٔ اشتباه باعث شد و env فعال نبود.

تحلیل: پایتون استفاده‌شده پکیج tensorflow را در مسیرهای import خود نداشت.

اقدام:

```powershell
python -m venv venv
& .\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
python -m pip install --upgrade tensorflow
python -c "import tensorflow as tf; print('TF', tf.__version__)"
```

نتیجه: `TF 2.20.0` یا نسخهٔ نصب‌شده نمایش داده شد.

2) هشدار/خطای NumPy: ماژول با NumPy 1.x کامپایل شده است ولی NumPy 2.x اجرا شده

لاگ نمونه (کوتاه‌شده):

```
A module that was compiled using NumPy 1.x cannot be run in
NumPy 2.2.6 as it may crash. ...
```

تحلیل: بسته‌های باینری (مانند opencv، matplotlib یا برخی بسته‌های keras/TF) با نسخهٔ قدیمی NumPy ساخته شده‌اند.

اقدام:

```powershell
python -m pip install 'numpy<2' --force-reinstall
```

نتیجه: numpy به 1.26.4 تغییر کرد و خطای مرتبط حذف شد.

3) ImportError: cannot import name 'ImageDataGenerator' from 'keras.preprocessing.image'

لاگ نمونه:

```
ImportError: cannot import name 'ImageDataGenerator' from 'keras.preprocessing.image'
```

محل: `src/train.py` و `src/data/feature_extractor.py`

تحلیل: استفاده از `keras` مستقل باعث ناسازگاری با `tensorflow` نصب‌شده شد؛ باید از `tensorflow.keras` استفاده شود.

اقدام (تغییرات کد):

قبل:

```python
from keras.applications.vgg16 import VGG16
from keras.preprocessing.image import ImageDataGenerator
from keras import layers, Model, optimizers
```

بعد:

```python
from tensorflow.keras.applications.vgg16 import VGG16
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras import layers, Model, optimizers
```

4) ModuleNotFoundError: No module named 'configs' / No module named 'data'

لاگ نمونه:

```
ModuleNotFoundError: No module named 'configs'
ModuleNotFoundError: No module named 'data'
```

محل: importهای ابتدای `src/train.py` و فایل‌های وابسته.

تحلیل: وقتی فایل پایتون را مستقیم اجرا می‌کنید (`python src\train.py`) مسیر پکیجی صحیح تنظیم نمی‌شود و importهای مطلق محلی شکست می‌خورند.

دو راه حل:

- اجرای ماژولی از ریشه:

```powershell
Set-Location 'C:\Users\hami-3\Desktop\AI based'
& .\venv\Scripts\Activate.ps1
python -m src.train
```

- یا اصلاح importها به شکل نسبی داخل بسته:

مثال تغییرات انجام‌شده:

```diff
# src/train.py
- from data.feature_extractor import extract_features
+ from .data.feature_extractor import extract_features

# src/data/feature_extractor.py
- from models.conv_base import conv_base
+ from ..models.conv_base import conv_base
```

5) FileNotFoundError: 'datasets\\train'

لاگ نمونه:

```
FileNotFoundError: [WinError 3] The system cannot find the path specified: 'datasets\\train'
```

تحلیل: تابع `flow_from_directory` مکان دیتاست را انتظار دارد؛ اگر مسیر وجود نداشته باشد خطا ایجاد می‌شود.

اقدام: ایجاد دیتاست نمونه با این ساختار:

```
datasets/
  train/
    hijab/
    no_hijab/
  validation/
    hijab/
    no_hijab/
```

و قرار دادن چند تصویر نمونه (با PIL در اسکریپت ایجاد شد).

## تغییرات دقیق کدی (فایل‌ها و خطوط مربوطه)

- `src/train.py`
  - تغییر: `from data.feature_extractor import extract_features` → `from .data.feature_extractor import extract_features`
  - تغییر: `from keras.applications.vgg16 import VGG16` → `from tensorflow.keras.applications.vgg16 import VGG16`

- `src/data/feature_extractor.py`
  - تغییر: `from keras.preprocessing.image import ImageDataGenerator` → `from tensorflow.keras.preprocessing.image import ImageDataGenerator`
  - تغییر: `from models.conv_base import conv_base` → `from ..models.conv_base import conv_base`

- `src/models/conv_base.py`
  - تغییر: `from keras.applications import VGG16` → `from tensorflow.keras.applications.vgg16 import VGG16`

> اگر می‌خواهید diff کامل git را ببینید، می‌توانم فایل‌های تغییر‌یافته را با `git diff` یا با یک patch جداگانه صادر کنم.

## فرمان‌های اجرا و خروجی نمونه (ترکیب شده از لاگ‌ها)

1. آماده‌سازی محیط:

```powershell
Set-Location 'C:\Users\hami-3\Desktop\AI based'
python -m venv venv
& .\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
python -m pip install --upgrade tensorflow
python -m pip install 'numpy<2' --force-reinstall
```

خروجی نمونه پس از import tensorflow:

```
TF 2.20.0
2025-12-28 11:10:24.363548: I tensorflow/core/util/port.cc:153] oneDNN custom operations are on...
```

خروجی نمونهٔ `flow_from_directory` برای دیتاست نمونه:

```
Found 6 images belonging to 2 classes.
FOUND {'hijab': 0, 'no_hijab': 1}
```

## پیشنهاد برای تست محلی (روتین تست)
1. فعال کردن venv و اجرای دستورات نصب.
2. اجرای یک اسکریپت کوتاه که importهای اصلی را تست کند:

```python
import sys
print('EXE:', sys.executable)
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
print('OK imports')
```

3. ساخت دیتاست نمونه (اسکریپت موجود) و اجرای `python -m src.train` پس از کاهش مقدارهای `configs` برای تست سریع.

## الگوی ثبت باگ (Template برای آینده)
- عنوان: یک خط توصیفی کوتاه
- لاگ کامل: کپی خروجی ترمینال
- فایل/سطر مرتبط: مسیر فایل و شماره‌سطر (اگر مشخص)
- تحلیل علت: یک پاراگراف کوتاه
- راه‌حل پیشنهادی: دستور/تغییر کد
- وضعیت پس از حل: موفق/ناموفق و خروجی تست

---

اگر این سطح از جزئیات کافی است، می‌توانم همین حالا `configs/config.py` را برای اجرای آزمایشی کوچک اصلاح و `python -m src.train` را اجرا کنم و لاگ کامل اجرای آموزش را برایتان ذخیره کنم. برای ادامه بگویید "ادامه بده".  


