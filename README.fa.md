# قالب سرویس LLM

[English](README.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [مجوز](LICENSE)

یک پایه عمومی و production-oriented مبتنی بر FastAPI برای ساخت سرویس‌هایی است که
با APIهای سازگار با OpenAI ارتباط برقرار می‌کنند.

این پروژه عمداً به خلاصه‌سازی، ترجمه، RAG یا Agent محدود نشده است. هدف آن فراهم‌کردن
زیرساخت مشترک شامل API، مدیریت تنظیمات، اتصال به مدل، لاگ، خطا، تست و Docker است تا
منطق کسب‌وکار هر پروژه به‌صورت جداگانه روی آن اضافه شود.

## قابلیت‌ها

- کلاینت async برای APIهای سازگار با OpenAI
- endpoint عمومی `POST /v1/generate`
- جداسازی route، service و provider client
- تنظیمات کامل از environment و فایل `.env`
- محدودیت حجم ورودی و تعداد درخواست‌های هم‌زمان
- احراز هویت اختیاری با API Key
- Request ID و لاگ JSON
- پاسخ خطای یکپارچه
- health checkهای liveness و readiness
- Docker امن‌تر با کاربر non-root و filesystem فقط‌خواندنی
- build قابل تکرار با `uv.lock`
- تست، lint، type checking، CI، CodeQL و Dependabot
- فایل‌های استاندارد پروژه متن‌باز

## اجرای سریع

پس از ساخت repository، یک بار `uv lock` را اجرا و فایل `uv.lock` را commit کن.

```bash
cp .env.example .env
uv sync
uv run python -m app
```

Swagger در `http://localhost:8000/docs` در دسترس است.

## اجرا با Docker

```bash
cp .env.example .env
docker compose up --build
```

هیچ تنظیم application در Dockerfile قرار نگرفته است. همه تنظیمات runtime از `.env`
خوانده می‌شوند.

## توسعه برای یک کاربرد مشخص

برای ساخت سرویس خلاصه‌سازی، ترجمه یا استخراج اطلاعات، یک schema، service و route
اختصاصی اضافه کن. منطق domain را مستقیماً داخل endpoint عمومی قرار نده.

برای جزئیات بیشتر، فایل‌های [معماری](docs/ARCHITECTURE.md) و
[شخصی‌سازی](docs/CUSTOMIZATION.md) را ببین.

## نکته production

این template پایه مناسبی برای production است، اما امنیت و مقیاس‌پذیری نهایی به محیط
استقرار بستگی دارد. پیش از عمومی‌کردن سرویس، احراز هویت، TLS، secret manager، quota،
مانیتورینگ و سیاست نگهداری داده را متناسب با زیرساخت خود تنظیم کن.

## مجوز

پروژه تحت [MIT License](LICENSE) منتشر شده است.
