<p align="center">
  <img src="assets/logo.svg" alt="UI/UX Studio Logo" width="84" height="84" />
</p>

# UI/UX Studio — Multi-Harness Agent Plugin & Skills

<p align="center">
  <strong>English</strong> · <a href="#فارسی-persian">فارسی (Persian)</a>
</p>

Modular UI/UX design studio plugin and skill bundle with native **Persian / RTL / Jalali** support, **WCAG 2.2 AA** accessibility enforcement, **UI motion craft**, and **evidence-backed auditing**.  
Compatible with **Antigravity**, **OpenCode**, **Pi / Pi Desktop**, **Z-Code**, and **DeepSeek Harness (DSH)**.

## What's Included (v2.1.0)
- **`ui-discovery`** (`skills/ui-discovery/SKILL.md`): Subject-grounded 1–2 round discovery wizard that **always asks and waits for the user** before UI coding (unless `.agents/ui-contract.yaml` or `DESIGN.md` already locks the style). Proposes 3 tailored visual directions for the user's domain, captures theme/accent/motion personality and `boldness_anchor`, includes an **offline interactive HTML Style Playground** (`preview-template.html`), and generates WCAG-verified **Design Tokens** (`tokens-template.css`).
- **`ux-master-architect`** (`skills/ux-master-architect/SKILL.md`): End-to-end UX architecture, Steve Krug & Nielsen's 10 Heuristics, Click/Field Budget, all 6 mandatory UI states, Two-Pass Anti-AI-Slop Self-Critique (`references/anti-ai-slop.md`), natural **Persian UX microcopy** (`references/persian-microcopy.md`), WCAG 2.2 AA, and Persian RTL / BiDi / Jalali standards.
- **`ui-motion-craft`** (`skills/ui-motion-craft/SKILL.md`): Frequency-based animation discipline (0–100ms on 100+/day actions), real-world `ease-out` / spring physics (`references/motion-rules.md`), interruptibility, compositor-only performance, and `prefers-reduced-motion` accessibility.
- **`ui-audit`** (`skills/ui-audit/SKILL.md`): Read-only, evidence-backed auditor with a **3-part Proof Gate** (Contract, Runtime, Correction), falsification pass, `Improve first` recommendation, self-contained fix plans (`design-plans/`), and a zero-dependency **static RTL/BiDi/A11y/Motion auditor** (`scripts/audit-ui.py` + unit tests).
- **`rules/AGENTS.md`**: Always-on Hard Gate (ask style before coding), lightweight 1–2 skill routing table, and UX/RTL/Motion/A11y guardrails.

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
- `--link`: Symlink plugin/skills instead of copying (keeps a live link to this repo).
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

## Validation & Tests

```bash
# Validate Antigravity plugin schema
agy plugin validate --strict .

# Run static auditor unit tests
python3 -m unittest discover -s skills/ui-audit/scripts -p 'test_*.py' -v
```

---

<div id="فارسی-persian" dir="rtl" align="right">

# استودیو UI/UX — پلاگین و اسکیل چندهارنسه

<p align="center">
  <a href="#uiux-studio--multi-harness-agent-plugin--skills">English</a> · <strong>فارسی (Persian)</strong>
</p>

پلاگین و مجموعه اسکیل ماژولار طراحی UI/UX تعاملی با پشتیبانی بومی از **فارسی، RTL و تقویم جلالی**، استاندارد **WCAG 2.2 AA**، **فیزیک حرکت (Motion Craft)** و **ممیزی مبتنی بر شواهد**.  
سازگار با **Antigravity**، **OpenCode**، **Pi / Pi Desktop**، **Z-Code** و **DeepSeek Harness (DSH)**.

## محتویات (نسخهٔ ۲.۱.۰)
- **`ui-discovery`** (`skills/ui-discovery/SKILL.md`): ویزارد تطبیقی ۱ تا ۲ مرحله‌ای که **همیشه قبل از کدنویسی از کاربر می‌پرسد و منتظر پاسخ می‌ماند** (مگر `.agents/ui-contract.yaml` یا `DESIGN.md` از قبل ثبت شده باشد). ۳ جهت بصری اختصاصی متناسب با موضوع پروژه پیشنهاد می‌دهد، تم، رنگ، حس حرکتی و `boldness_anchor` را ثبت می‌کند و **Playground تعاملی آفلاین HTML** (`preview-template.html`) و **Design Tokens** (`tokens-template.css`) دارد.
- **`ux-master-architect`** (`skills/ux-master-architect/SKILL.md`): معماری UX، قوانین Krug و Nielsen، هر ۶ وضعیت اجباری UI، فرایند دو مرحله‌ای ضدکلیشهٔ AI (`references/anti-ai-slop.md`)، بانک **ریزمتن‌های طبیعی فارسی** (`references/persian-microcopy.md`)، دسترسی‌پذیری WCAG 2.2 AA و استانداردهای فارسی/RTL/جلالی.
- **`ui-motion-craft`** (`skills/ui-motion-craft/SKILL.md`): استانداردهای فیزیک حرکت و انیمیشن (نقشهٔ تکرار تعامل، منحنی‌های `ease-out` و Spring، قابل قطع بودن انیمیشن، پرفورمنس GPU و `prefers-reduced-motion`).
- **`ui-audit`** (`skills/ui-audit/SKILL.md`): ممیزی Read-Only مبتنی بر شواهد با **دروازهٔ اثبات سه‌گانه (Proof Gate)**، مرحلهٔ ابطال‌گرایی، پیشنهاد `Improve first`، تولید پلن‌های خودبسنده در `design-plans/` و اسکریپت **ممیزی استاتیک RTL/BiDi/A11y/Motion** (`scripts/audit-ui.py` همراه با تست واحد).
- **`rules/AGENTS.md`**: قوانین همیشه-فعال با قفل اجباری پرسش سبک قبل از کدنویسی و جدول مسیریابی سبک (حداکثر ۱–۲ اسکیل در هر تسک).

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

## اعتبارسنجی و تست‌ها

<div dir="ltr" align="left">

```bash
agy plugin validate --strict .
python3 -m unittest discover -s skills/ui-audit/scripts -p 'test_*.py' -v
```

</div>

</div>
