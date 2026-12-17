# UI/UX Studio — Multi-Harness Agent Plugin & Skills

پلاگین و مجموعه اسکیل جامع طراحی UI/UX تعاملی با پشتیبانی بومی از فارسی، RTL و تقویم جلالی.  
سازگار با **Antigravity**، **OpenCode**، **Pi Desktop**، **Z-Code** و **DeepSeek Harness (DSH)**.

## محتویات
- **`ui-discovery`** (`skills/ui-discovery/SKILL.md`): ویزارد تعاملی تشخیص خودکار پلتفرم، انتخاب Design System، سبک بصری، چیدمان و تولید پیش‌نمایش زنده HTML/RTL
- **`ux-master-architect`** (`skills/ux-master-architect/SKILL.md`): معماری UX، قوانین Krug و Nielsen، حذف اصطکاک، حالت‌های ۶گانه، WCAG 2.2 AA و استانداردهای فارسی/RTL/جلالی
- **`rules/AGENTS.md`**: قوانین همیشه-فعال (Guardrails) برای تمام تسک‌های فرانت‌اند

## نصب سریع (همهٔ هارنس‌ها)
```bash
git clone https://github.com/monsenel/antigravity-ui-ux-studio.git
cd antigravity-ui-ux-studio

# تشخیص خودکار و نصب روی همهٔ هارنس‌های نصب‌شده روی سیستم شما
./install.sh

# یا نصب روی همهٔ هارنس‌ها
./install.sh --all

# یا انتخاب هارنس مشخص
./install.sh --antigravity --opencode --pi --zcode --dsh
```

### گزینه‌های مفید `install.sh`
- `--link`: نصب با symlink (تغییرات ریپو مستقیم اعمال می‌شود)
- `--no-rules`: نصب فقط اسکیل‌ها بدون اضافه کردن بخش Guardrails به `AGENTS.md`
- `--uninstall`: حذف کامل اسکیل‌ها و بخش Guardrails از هارنس‌های انتخاب‌شده

## مسیر نصب در هر هارنس
| هارنس | مسیر اسکیل‌ها | مسیر قوانین (`AGENTS.md`) |
| :--- | :--- | :--- |
| **Antigravity** | `~/.gemini/config/plugins/ui-ux-studio/` | داخل پلاگین (`rules/AGENTS.md`) |
| **OpenCode** | `~/.config/opencode/skills/` | `~/.config/opencode/AGENTS.md` |
| **Pi / Pi Desktop** | `~/.pi/agent/skills/` | `~/.pi/agent/AGENTS.md` |
| **Z-Code** | `~/.zcode/skills/` | `~/.zcode/AGENTS.md` |
| **DeepSeek Harness** | `~/.dsh/skills/` | `~/.dsh/AGENTS.md` |

## اعتبارسنجی پلاگین Antigravity
```bash
agy plugin validate --strict .
```

## نحوه استفاده
در چت هر یک از هارنس‌ها کافی است بنویسید:
- درخواست اجرای `ui-discovery` برای شروع ویزارد تعاملی طراحی
- یا مستقیم درخواست طراحی صفحه/داشبورد جدید یا ممیزی UX بدهید تا `ui-discovery` و `ux-master-architect` فعال شوند.
