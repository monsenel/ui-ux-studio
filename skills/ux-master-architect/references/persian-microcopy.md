# Natural Persian (Farsi) UX Microcopy Reference

Use natural, calm, blame-free Persian with proper **ZWNJ (نیم‌فاصله `\u200C`)**. Never use stiff translated phrasing (`ثبت اطلاعات فرم با خطا مواجه شد`, `آیا مطمئن هستید؟`, `تأیید`).

## 1. Action-Specific Buttons (Never Generic `تأیید` / `ثبت`)
- Save changes: `ذخیره تغییرات` (in-flight: `در حال ذخیره...` → `ذخیره شد ✓`)
- Create item: `ایجاد سفارش جدید` / `افزودن کاربر` / `ساخت پروژه`
- Cancel / Close: `انصراف` / `بستن`
- Reset filters: `پاک کردن فیلترها`
- Retry: `تلاش مجدد`
- Destructive confirm (explicit verb): `حذف دائمی پروژه` / `لغو اشتراک`

## 2. Empty States (First-Time vs. Zero Search Results)
- **First-Time Empty:**
  - Title: `هنوز سفارشی ثبت نشده است`
  - Body: `با ایجاد اولین سفارش، وضعیت ارسال و فاکتورها همین‌جا نمایش داده می‌شود.`
  - CTA: `ایجاد اولین سفارش`
- **Zero Search / Filter Results:**
  - Title: `نتیجه‌ای با این فیلترها پیدا نشد`
  - Body: `عبارت جست‌وجو را تغییر دهید یا فیلترهای فعال را پاک کنید.`
  - CTA: `پاک کردن فیلترها`

## 3. Three-Part Error Messages (What + Why + How to Fix)
- **Network failure:**
  - `ذخیره تغییرات انجام نشد — اتصال اینترنت برقرار نیست. اطلاعاتی که وارد کرده‌اید حفظ شده است؛ دوباره تلاش کنید.` + `[تلاش مجدد]`
- **Invalid email/account:**
  - `حسابی با این ایمیل پیدا نشد. املای ایمیل را بررسی کنید یا با شماره موبایل وارد شوید.`
- **Validation (blur-triggered, blame-free):**
  - `شماره موبایل باید ۱۱ رقم باشد و با ۰۹ شروع شود.`
  - `شماره شبا باید با IR شروع شود و ۲۴ رقم داشته باشد.`

## 4. Undo Toasts (Reversible Actions — 5–8s, No Confirmation Modal)
- Archive: `سفارش #۴۰۹۱ بایگانی شد.` + `[بازگردانی]`
- Move to trash: `مورد به سطل زباله منتقل شد.` + `[لغو حذف]`
- Bulk update: `وضعیت ۵ سفارش به «ارسال‌شده» تغییر یافت.` + `[بازگردانی]`

## 5. Irreversible Confirmation Modals (High Blast Radius Only)
- Title: `حذف دائمی پروژه «فروشگاه مرکزی»؟`
- Body: `این کار قابل بازگشت نیست و تمام تاریخچه و فایل‌های پروژه برای همیشه پاک می‌شوند.`
- Primary destructive button: `حذف دائمی پروژه` | Secondary: `انصراف`

## 6. Offline / Restricted States
- **Offline banner:** `اتصال به سرور قطع شده است. تغییرات جدید تا زمان برقراری اتصال ذخیره نمی‌شوند.` + `[بررسی اتصال]`
- **Permission restricted:** `دسترسی شما به بخش گزارش‌های مالی محدود است. برای دریافت دسترسی با مدیر سیستم تماس بگیرید.`

## 7. Jalali Date Quick-Select Presets & Relative Time
- Presets: `امروز` · `دیروز` · `۷ روز اخیر` · `۳۰ روز اخیر` · `این ماه` · `ماه گذشته`
- Relative timestamps: `لحظاتی پیش` · `۵ دقیقه پیش` · `۲ ساعت پیش` · `دیروز ساعت ۱۴:۲۰` (always show full Jalali date on hover/tooltip)
- Currency formatting: `۱,۲۵۰,۰۰۰ تومان` (always state `تومان` or `ریال` explicitly; never bare numbers)
