<p align="center">
  <img src="assets/logo.svg" alt="UI/UX Studio Logo" width="84" height="84" />
</p>

# UI/UX Studio — Multi-Harness Agent Plugin & Skills

<p align="center">
  <strong>English</strong> · <a href="#فارسی-persian">فارسی (Persian)</a>
</p>

Interactive UI/UX design studio plugin and skill bundle with native **Persian / RTL / Jalali** support, **WCAG 2.2 AA** accessibility enforcement, and frictionless UX architecture.  
Compatible with **Antigravity**, **OpenCode**, **Pi / Pi Desktop**, **Z-Code**, and **DeepSeek Harness (DSH)**.

## What's Included
- **`ui-discovery`** (`skills/ui-discovery/SKILL.md`): Interactive 2-round discovery wizard with an **offline interactive HTML Style Playground** (`preview-template.html`, with live style/theme/RTL/accent toggles and 1-click `UI_CONTRACT` copy), persistent project contract memory (`.agents/ui-contract.yaml`), and WCAG-verified **Design Tokens** (`tokens-template.css`).
- **`ux-master-architect`** (`skills/ux-master-architect/SKILL.md`): End-to-end UX architecture, Steve Krug & Nielsen's 10 Heuristics, Click/Field Budget auditing, a zero-dependency **static RTL & A11y auditor** (`scripts/audit-ui.py`), a natural **Persian UX microcopy bank** (`references/persian-microcopy.md`), all 6 mandatory UI states, WCAG 2.2 AA accessibility, and Persian RTL / BiDi / Jalali standards.
- **`rules/AGENTS.md`**: Always-on frontend UX, accessibility, `.agents/ui-contract.yaml` auto-reuse, and RTL/BiDi guardrails.

## Quick Install (All Harnesses)

```bash
git clone https://github.com/monsenel/ui-ux-studio.git
cd ui-ux-studio

# Auto-detect and install for all supported harnesses on your machine
./install.sh

# Or install for all 5 harnesses
./install.sh --all

# Or pick specific harnesses
./install.sh --antigravity --opencode --pi --zcode --dsh
```

### Installer Options
- `--link`: Symlink skills instead of copying (keeps a live link to this repo).
- `--no-rules`: Install skills only without adding the guardrails block to `AGENTS.md`.
- `--uninstall`: Cleanly remove installed skills and the marked guardrails block from selected harnesses.

## Install Paths by Harness

| Harness | Skills Path | Global Rules (`AGENTS.md`) |
| :--- | :--- | :--- |
| **Antigravity** | `~/.gemini/config/plugins/ui-ux-studio/` | Bundled (`rules/AGENTS.md`) |
| **OpenCode** | `~/.config/opencode/skills/` | `~/.config/opencode/AGENTS.md` |
| **Pi / Pi Desktop** | `~/.pi/agent/skills/` | `~/.pi/agent/AGENTS.md` |
| **Z-Code** | `~/.zcode/skills/` | `~/.zcode/AGENTS.md` |
| **DeepSeek Harness** | `~/.dsh/skills/` | `~/.dsh/AGENTS.md` |

## Antigravity Validation

```bash
agy plugin validate --strict .
```

## Usage
In any supported agent chat:
- Ask to run **`ui-discovery`** to start the interactive UI style wizard (with optional live HTML preview).
- Or directly request a new page, dashboard, form, or UX audit—`ui-discovery` and `ux-master-architect` will engage automatically.

---

<div id="فارسی-persian" dir="rtl" align="right">

# استودیو UI/UX — پلاگین و اسکیل چندهارنسه

<p align="center">
  <a href="#uiux-studio--multi-harness-agent-plugin--skills">English</a> · <strong>فارسی (Persian)</strong>
</p>

پلاگین و مجموعه اسکیل جامع طراحی UI/UX تعاملی با پشتیبانی بومی از **فارسی، RTL و تقویم جلالی**، استاندارد **WCAG 2.2 AA** و معماری UX کم‌اصطکاک.  
سازگار با **Antigravity**، **OpenCode**، **Pi / Pi Desktop**، **Z-Code** و **DeepSeek Harness (DSH)**.

## محتویات
- **`ui-discovery`** (`skills/ui-discovery/SKILL.md`): ویزارد تعاملی ۲ مرحله‌ای همراه با **Playground تعاملی و آفلاین HTML** (`preview-template.html` با سوییچ زندهٔ سبک، تم، رنگ، RTL/LTR و کپی تک‌کلیکی `UI_CONTRACT`)، ذخیرهٔ حافظهٔ قرارداد پروژه (`.agents/ui-contract.yaml`) و قالب **Design Tokens** (`tokens-template.css`).
- **`ux-master-architect`** (`skills/ux-master-architect/SKILL.md`): معماری UX، قوانین Krug و Nielsen، اسکریپت **ممیزی خودکار RTL و A11y** (`scripts/audit-ui.py`)، بانک **ریزمتن‌های طبیعی فارسی** (`references/persian-microcopy.md`)، هر ۶ وضعیت اجباری UI، دسترسی‌پذیری WCAG 2.2 AA و استانداردهای فارسی/RTL/جلالی.
- **`rules/AGENTS.md`**: قوانین همیشه-فعال (Guardrails) با خواندن خودکار `.agents/ui-contract.yaml` برای تمام تسک‌های فرانت‌اند.

## نصب سریع (همهٔ هارنس‌ها)

<div dir="ltr" align="left">

```bash
git clone https://github.com/monsenel/ui-ux-studio.git
cd ui-ux-studio

# تشخیص خودکار و نصب روی همهٔ هارنس‌های نصب‌شده روی سیستم شما
./install.sh

# یا نصب روی همهٔ ۵ هارنس
./install.sh --all

# یا انتخاب هارنس مشخص
./install.sh --antigravity --opencode --pi --zcode --dsh
```

</div>

### گزینه‌های نصاب (`install.sh`)
- `--link`: نصب با symlink به‌جای کپی (تغییرات ریپو مستقیم اعمال می‌شود).
- `--no-rules`: نصب فقط اسکیل‌ها بدون اضافه کردن بخش Guardrails به `AGENTS.md`.
- `--uninstall`: حذف کامل اسکیل‌ها و بلوک Guardrails از هارنس‌های انتخاب‌شده.

## مسیر نصب در هر هارنس

| هارنس | مسیر اسکیل‌ها | مسیر قوانین (`AGENTS.md`) |
| :--- | :--- | :--- |
| **Antigravity** | `~/.gemini/config/plugins/ui-ux-studio/` | داخل پلاگین (`rules/AGENTS.md`) |
| **OpenCode** | `~/.config/opencode/skills/` | `~/.config/opencode/AGENTS.md` |
| **Pi / Pi Desktop** | `~/.pi/agent/skills/` | `~/.pi/agent/AGENTS.md` |
| **Z-Code** | `~/.zcode/skills/` | `~/.zcode/AGENTS.md` |
| **DeepSeek Harness** | `~/.dsh/skills/` | `~/.dsh/AGENTS.md` |

## اعتبارسنجی پلاگین Antigravity

<div dir="ltr" align="left">

```bash
agy plugin validate --strict .
```

</div>

## نحوه استفاده
در چت هر یک از هارنس‌ها کافی است:
- درخواست اجرای **`ui-discovery`** بدهید تا ویزارد تعاملی طراحی (و در صورت نیاز پیش‌نمایش زنده HTML) اجرا شود.
- یا مستقیم درخواست طراحی صفحه/داشبورد جدید یا ممیزی UX بدهید تا `ui-discovery` و `ux-master-architect` به‌صورت خودکار فعال شوند.

</div>
