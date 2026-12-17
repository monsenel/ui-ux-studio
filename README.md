# UI/UX Studio Plugin for Antigravity

پلاگین جامع طراحی UI/UX تعاملی با پشتیبانی بومی از فارسی، RTL و تقویم جلالی.

## قابلیت‌ها
- تشخیص خودکار پلتفرم (Web / Mobile / Desktop) از ساختار پروژه
- ویزارد تعاملی انتخاب نوع محصول، Design System، سبک بصری و چیدمان
- تولید صفحه HTML زنده برای مشاهده و مقایسه سبک‌ها قبل از کدنویسی
- قوانین همیشه-فعال برای WCAG 2.2 AA و استانداردهای فارسی/RTL
- اتصال مستقیم به معماری `ux-master-architect`

## نصب و اعتبارسنجی
```bash
git clone https://github.com/monsenel/antigravity-ui-ux-studio.git
agy plugin validate --strict ./antigravity-ui-ux-studio
agy plugin install ./antigravity-ui-ux-studio
```

## نحوه استفاده
در چت Antigravity کافی است بنویسید:
- `/ui-discovery` برای شروع ویزارد تعاملی طراحی
- یا مستقیم درخواست طراحی صفحه/داشبورد جدید بدهید تا خودکار فعال شود.
