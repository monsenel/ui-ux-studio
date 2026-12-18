# Natural Persian (Farsi) UX Microcopy, Orthography & Font Pairing

Use natural, calm, blame-free Persian with strict orthography. Never use stiff bureaucratic or machine-translated phrasing.

---

## 1. Persian Orthography & Anti-Robotic-Persian Rules

1. **Strict Persian Characters Only:** Always use Persian `ی` (`\u06CC`) and `ک` (`\u06A9`) — never Arabic `ي` (`\u064A`), `ك` (`\u0643`), or Arabic-Indic digits `٠-٩`.
2. **Proper ZWNJ (نیم‌فاصله `\u200C`):**
   - Verbal prefixes: `می‌شود`، `نمی‌تواند`، `می‌خواهید` (never `میشود` or `می شود`).
   - Plurals: `سفارش‌ها`، `کاربرها`، `فیلترها` (never `سفارش ها`).
   - Enclitics & compounds: `خانه‌ام`، `بزرگ‌تر`، `پیش‌فرض`، `ذخیره‌سازی`، `جست‌وجو`.
3. **Persian Punctuation:** Use `،` (comma), `؛` (semicolon), `؟` (question mark), and `«...»` (guillemets) in Persian prose — never Latin `, ; ? "..."` inside Persian sentences. No space before punctuation; one space after.
4. **Ban Bureaucratic / AI-Sounding Persian Tells in UI:**
   - Replace `می‌باشد` → `است`
   - Replace `لازم به ذکر است` / `شایان ذکر است` → delete filler, state the fact directly
   - Replace `انجام پذیرفت` / `با موفقیت به ثبت رسید` → `ثبت شد` / `ذخیره شد`
   - Replace `ثبت اطلاعات فرم با خطا مواجه شد` → `ذخیره انجام نشد — ...`
   - Replace `آیا از حذف این مورد اطمینان دارید؟` (for reversible actions) → instant action + Undo toast `[بازگردانی]`
5. **Register Matching (لحن متناسب با محصول):**
   - **Admin / B2B / Finance:** Clean, direct, respectful standard Persian (`ذخیره تغییرات`، `فیلترها را پاک کنید`).
   - **Consumer / Lifestyle / Food:** Warm, approachable, plain verbs (`سفارشت ثبت شد`، `دوباره امتحان کن`) — never overly formal/stiff.

---

## 2. Free Persian UI Font Pairing (SIL OFL — Subject-Grounded)

Do not default blindly to one font for every brief. Match the Persian typeface to the subject matter (use at most **one** display font per page):

| Font | Personality | Best For | Avoid For |
|---|---|---|---|
| **Vazirmatn** | Neutral, crisp, contemporary (the Persian Inter) | Default UI, dashboards, SaaS, documentation, body text | — |
| **Sahel** | Modern, slightly condensed, crisp | Dashboards, compact UI labels, headings | Dense long-form prose |
| **Shabnam** | Softer, slightly rounded Vazir sibling | Friendly consumer apps, portals, warm body copy | Ultra-strict legal/financial consoles |
| **Samim** | Sober, high-legibility reading face | Long reports, knowledge bases, articles | Large display headlines |
| **Parastoo** | Bookish, literary, subtle serif warmth | Editorial magazines, literary/cultural sites | Modern tech dashboards |
| **Gandom** | Warm, rounded, casual | Food, kids, lifestyle, casual brands | Corporate/enterprise admin panels |
| **Lalezar / Tanha** | Expressive display (`Lalezar`: bold poster; `Tanha`: airy thin) | Hero headlines, campaign banners (max 1 display face) | Body text or dense UI labels |

---

## 3. Action-Specific Buttons (Never Generic `تأیید` / `ثبت`)
- Save changes: `ذخیره تغییرات` (in-flight: `در حال ذخیره...` → `ذخیره شد ✓`)
- Publish / Send: `انتشار` → Toast: `منتشر شد` (keep action verb consistent end-to-end)
- Create item: `ایجاد سفارش جدید` / `افزودن کاربر` / `ساخت پروژه`
- Cancel / Close: `انصراف` / `بستن`
- Reset filters: `پاک کردن فیلترها`
- Retry: `تلاش مجدد`
- Destructive confirm (explicit verb): `حذف دائمی پروژه` / `لغو اشتراک`

---

## 4. Empty States (First-Time vs. Zero Search Results)
- **First-Time Empty:**
  - Title: `هنوز سفارشی ثبت نشده است`
  - Body: `با ایجاد اولین سفارش، وضعیت ارسال و فاکتورها همین‌جا نمایش داده می‌شود.`
  - CTA: `ایجاد اولین سفارش`
- **Zero Search / Filter Results:**
  - Title: `نتیجه‌ای با این فیلترها پیدا نشد`
  - Body: `عبارت جست‌وجو را تغییر دهید یا فیلترهای فعال را پاک کنید.`
  - CTA: `پاک کردن فیلترها`

---

## 5. Three-Part Error Messages (What + Why + How to Fix)
- **Network failure:**
  - `ذخیره تغییرات انجام نشد — اتصال اینترنت برقرار نیست. اطلاعاتی که وارد کرده‌اید حفظ شده است؛ دوباره تلاش کنید.` + `[تلاش مجدد]`
- **Invalid email/account:**
  - `حسابی با این ایمیل پیدا نشد. املای ایمیل را بررسی کنید یا با شماره موبایل وارد شوید.`
- **Validation (blur-triggered, blame-free):**
  - `شماره موبایل باید ۱۱ رقم باشد و با ۰۹ شروع شود.`
  - `شماره شبا باید با IR شروع شود و ۲۴ رقم داشته باشد.`

---

## 6. Undo Toasts (Reversible Actions — 5–8s, No Confirmation Modal)
- Archive: `سفارش #۴۰۹۱ بایگانی شد.` + `[بازگردانی]`
- Move to trash: `مورد به سطل زباله منتقل شد.` + `[لغو حذف]`
- Bulk update: `وضعیت ۵ سفارش به «ارسال‌شده» تغییر یافت.` + `[بازگردانی]`

---

## 7. Irreversible Confirmation Modals (High Blast Radius Only)
- Title: `حذف دائمی پروژه «فروشگاه مرکزی»؟`
- Body: `این کار قابل بازگشت نیست و تمام تاریخچه و فایل‌های پروژه برای همیشه پاک می‌شوند.`
- Primary destructive button: `حذف دائمی پروژه` | Secondary: `انصراف`

---

## 8. Offline / Restricted States
- **Offline banner:** `اتصال به سرور قطع شده است. تغییرات جدید تا زمان برقراری اتصال ذخیره نمی‌شوند.` + `[بررسی اتصال]`
- **Permission restricted:** `دسترسی شما به بخش گزارش‌های مالی محدود است. برای دریافت دسترسی با مدیر سیستم تماس بگیرید.`

---

## 9. Jalali Date Quick-Select Presets & Relative Time
- Presets: `امروز` · `دیروز` · `۷ روز اخیر` · `۳۰ روز اخیر` · `این ماه` · `ماه گذشته`
- Relative timestamps: `لحظاتی پیش` · `۵ دقیقه پیش` · `۲ ساعت پیش` · `دیروز ساعت ۱۴:۲۰` (always show full Jalali date on hover/tooltip)
- Currency formatting: `۱,۲۵۰,۰۰۰ تومان` (always state `تومان` or `ریال` explicitly; never bare numbers)
