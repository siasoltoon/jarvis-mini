# Jarvis Mini

دستیار شخصی محلی و ماژولار با رابط متنی، صوتی و داشبورد تحت وب.

## چشم‌انداز
- اجرای هسته روی کامپیوتر دسکتاپ ویندوز
- کنترل از لپ‌تاپ و موبایل در شبکه داخلی
- اتصال به Ollama و مدل‌های آنلاین در صورت نیاز
- حافظه، تاریخچه، ابزارها و افزونه‌های قابل توسعه
- تأیید کاربر پیش از عملیات حساس
- آمادگی برای اتصال Mini Automation Studio در آینده

## شروع Backend در ویندوز

PowerShell را در پوشه پروژه باز کنید:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
```

سپس این آدرس‌ها را باز کنید:
- API: http://127.0.0.1:8000/
- مستندات تعاملی: http://127.0.0.1:8000/docs
- بررسی سلامت: http://127.0.0.1:8000/api/v1/health

## امنیت
- فایل واقعی `.env` را هرگز commit نکنید.
- پوشه‌های داده و لاگ محلی در Git نادیده گرفته می‌شوند.
- سرور در شروع فقط روی localhost گوش می‌دهد؛ دسترسی شبکه داخلی تا زمان اضافه‌شدن احراز هویت فعال نمی‌شود.

## ساختار فعلی

```text
backend/
  app/
    api/
      health.py
    core/
      config.py
    main.py
docs/
  ARCHITECTURE.md
.env.example
.gitignore
requirements.txt
```

برای جزئیات معماری به [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) مراجعه کنید.
