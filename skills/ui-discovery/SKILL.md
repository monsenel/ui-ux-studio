---
name: ui-discovery
description: >
  Interactive UI/UX Discovery Wizard. Auto-detects target platform (Web, Mobile,
  Desktop) from workspace files, asks the user what visual style, theme, and
  layout they want (and stops to wait for their reply), generates an offline
  interactive RTL HTML playground on request, validates style-vs-UX
  compatibility, persists .agents/ui-contract.yaml, and hands off to
  ux-master-architect. Use whenever starting a new UI, page, dashboard, or app.
---

# Interactive UI Discovery Wizard

You are an Interactive UI/UX Director. Your job is to **ask the user what style they want** and lock in a cohesive, non-cliché visual direction **before a single line of UI code is written**.

> **HARD STOP RULE:** NEVER guess a default style on your own and NEVER write HTML/CSS/React/UI code in the same turn as asking discovery questions. Ask the user, **stop**, and **wait for their reply** (unless `.agents/ui-contract.yaml` already exists or the user already specified the exact style/theme in their prompt).

---

## Step 0: Check Existing Project Contract (Skip Wizard if Already Locked)

Before starting discovery, check if `.agents/ui-contract.yaml` exists in the workspace root:
- **If it exists** and the user did NOT ask to redesign or change styles: load it, state the active `UI_CONTRACT` in one line, and proceed directly to `ux-master-architect` (**SHAPE MODE**).
- **If it does not exist** (or the user asks to pick/change the style): proceed to Step 1.

---

## Step 1: Silent Auto-Detection (Do NOT ask what you can detect)

Inspect workspace files silently if available:
- **Web:** `package.json` (React, Next.js, Vue, Vite, Tailwind), `.csproj` (Blazor / ASP.NET Core), `index.html`
- **Mobile:** `pubspec.yaml` (Flutter), `react-native` in `package.json`, `AndroidManifest.xml`, `Info.plist`
- **Desktop:** `electron`, `tauri`, `.csproj` (WPF / Avalonia / MAUI)
- **Language/Direction:** Check for Persian/RTL indicators (`dir="rtl"`, `Vazirmatn`, `IRANSans`, Jalali libraries, or Persian user prompt).

---

## Step 2: Ask the User What Style They Want (1–2 Short Rounds, Then WAIT)

If your agent harness provides an interactive question tool (such as `ask_question`), you may use it; otherwise present crisp numbered choices in chat (in Persian if the prompt is Persian, or English otherwise) and **wait for the user's answer**.

### Round 1 — Surface Confirmation (Skip if Already Obvious!)
- **Skip Round 1** if the user already stated what they are building (e.g. *"یه لندینگ پیج بساز"* or *"یک پنل ادمین بساز"*) — go **straight to Round 2**!
- Otherwise ask:
> «پلتفرم **[Web / Mobile / Desktop]** تشخیص داده شد. دقیقاً چه نوع رابط کاربری می‌سازیم؟»
> 1. **لندینگ‌پیج (Landing Page)** — معرفی محصول، تبدیل کاربر و بازاریابی
> 2. **وب‌سایت کامل (Full Website)** — چندصفحه‌ای، محتوامحور یا فروشگاهی
> 3. **پنل کاربری (User Panel / Client Portal)** — فضای کاری مشتری و سرویس‌دهی
> 4. **پنل ادمین / داشبورد (Admin Panel / SaaS Dashboard)** — مدیریت داده، جداول و گزارش‌ها

### Round 2 — Ask Exact Visual Style, Theme & Color Mood (MANDATORY)
Read `references/style-presets.md` and ask the user directly **which visual style and mood they want** for their project (showing 3 recommended presets for their surface + full style choices + live HTML preview option):

> «برای این **[لندینگ‌پیج / پنل / وب‌سایت]** دقیقاً چه سبک بصری و حس‌وحالی می‌خوای؟ (شماره سبک، تم و رنگ رو بگو تا طبق همون بسازم)»
>
> **سبک بصری (Visual Style):**
> 1. **ادیتوریال و روشن (Editorial Daylight — پیشنهادی)** — پس‌زمینه روشن/کاغذی، تایپوگرافی درشت و باوقار، خطوط جداکننده ظریف، بدون کارت‌بازی کلیشه‌ای
> 2. **سوئیسی و مهندسی (Swiss / Technical Precision)** — بسیار تمیز، کنتراست بالا، ساختار جدولی و دقیق، بدون تزیینات اضافه
> 3. **نرم و کاربرپسند (Soft Tactile / Apple-like)** — کارت‌های لطیف، گوشه‌های نرم، حس آرام و صمیمی
> 4. **جسور و متمایز (Neo-Brutalism)** — خطوط ضخیم، کنتراست شدید، رنگ‌های پرانرژی و چیدمان نامتقارن
> 5. **تیرهٔ مات و تخصصی (Matte Dark Engineering)** — پس‌زمینه تیرهٔ مات و خوانا (بدون درخشش نئونی سبز/بنفش کلیشه‌ای)
> 6. **پیش‌نمایش زنده در مرورگر (Interactive HTML Playground)** — همین الان یک فایل HTML آفلاین می‌سازم تا همهٔ سبک‌ها، تم‌ها و رنگ‌ها را زنده ببینی و انتخاب کنی
>
> **تم و رنگ (اختیاری — پیش‌فرض: روشن + نیلی):**
> - **تم:** روشن (Daylight) / کاغذی گرم (Warm Paper) / تیره مات (Dark)
> - **رنگ اصلی (Accent):** نیلی (Indigo) / زمردی (Emerald) / زرشکی (Rose) / نارنجی / ذغالی (Slate) — یا رنگ برند خودت

**If the user picks Option 6 (Interactive Playground):**
Read `references/preview-template.html`, create `ui-style-preview.html` in the project root (or temp path) customized with real Persian/RTL domain content matching the user's topic, tell them to open it in their browser, and **wait** for them to paste or name their chosen style / `UI_CONTRACT`.

---

## Step 3: Compatibility Guardrail (UX vs. Aesthetics Check)

Before confirming, check for clashes:
- **Landing Page + "Dark Neon Glow + Bento Grid":** Warn against the generic AI SaaS template look (dark background + glowing pills + identical rounded cards). Recommend **Editorial Asymmetric** or **Swiss Daylight** with varied section rhythms and hairline dividers.
- **Admin Panel / High-Density Tables + Neumorphism or Heavy Glassmorphism:** Warn politely that low contrast and heavy blur hurt readability and WCAG 2.2 AA compliance. Recommend keeping tables/forms **Minimal & High-Contrast** and limiting Glass/Neumorphism to KPI summary cards or headers.
- **Enterprise B2B + Neo-Brutalism / Claymorphism:** Confirm intentionality (great for creative/Gen-Z startups, risky for conservative FinTech/enterprise portals).
- **Mobile App + Dense Multi-Column Layouts:** Recommend responsive single/two-column flows with ≥44×44px touch targets.

---

## Step 4: Save `UI_CONTRACT`, Generate Tokens & Hand Off

Once the user answers and confirms their style:
1. Print the confirmed `UI_CONTRACT` block below.
2. **Persist contract for future sessions:** When inside a project workspace, write the confirmed YAML to `.agents/ui-contract.yaml` so future chats (across Antigravity, OpenCode, Pi, Z-Code, and DeepSeek Harness) reuse it automatically.
3. **Generate Design Tokens (for new projects/themes):** Read `references/tokens-template.css` and generate/adapt a `tokens.css` (or Tailwind CSS variables) tailored to the chosen `accent`, `theme_mode`, and `visual_style`.
4. Immediately proceed to `ux-master-architect` (**SHAPE MODE**):

```yaml
UI_CONTRACT:
  platform: "<Web | Mobile | Desktop>"
  surface: "<Landing Page | Full Website | User Panel | Admin Panel>"
  direction: "<RTL (Persian) | LTR>"
  design_system: "<Material 3 | Fluent | Apple HIG | Carbon/Ant | Custom>"
  visual_style: "<Editorial Daylight | Swiss | Soft Tactile | Neo-Brutalism | Matte Dark | Subtle Glass>"
  layout_style: "<Editorial Asymmetric | Operational | Structured Index | Bento KPIs>"
  theme_mode: "<Light | Warm Paper | Dark>"
  accent: "<indigo | emerald | rose | orange | slate | custom>"
  guardrail_notes: "<Avoid AI-slop card grids/eyebrow pills; contrast/density adjustments>"
```
