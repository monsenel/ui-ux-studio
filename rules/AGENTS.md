# UI/UX Studio Guardrails & Skill Routing

Whenever generating, editing, or reviewing frontend UI code:

1. **HARD GATE — Ask Style Before Coding:** Check for `.agents/ui-contract.yaml` or a current `DESIGN.md` in the project root first. If one exists, follow it automatically. If NEITHER exists and the user has NOT explicitly named their desired visual style/theme/colors in their prompt, **STOP and invoke `ui-discovery` to propose tailored visual directions (plus theme, accent, motion feel, and optional live HTML playground) and WAIT for the user's reply before writing any UI code.** Never silently invent a default style.
2. **Skill Routing (Load at most 1–2 relevant skills per task):**
   - Starting new UI or picking style → `ui-discovery` → `ux-master-architect`
   - UX architecture, forms/tables, 6 states, Persian RTL/Jalali → `ux-master-architect`
   - Animations, transitions, springs, micro-interactions → `ui-motion-craft`
   - Reviewing/auditing existing UI code or writing fix plans → `ui-audit`
3. **Subject-Grounded Anti-AI-Slop:** Derive palette, typography, and layout from the brief's real subject matter with ONE clear `boldness_anchor`. Reject both Gen-1 slop (dark `#090d16` + neon glow + eyebrow pill spam + repetitive bento/icon-box cards) and Gen-2 slop (automatic warm cream + artificial `01/02/03` numbering on non-sequential content + `→` on every button).
4. **UX & Motion Discipline:** At most ONE primary CTA per viewport/card, all 6 UI states (Ideal, Empty, Loading, Overflow, Error, Restricted), and Undo toast instead of confirmation modals for reversible actions. Never use `transition: all` / `transition-all`, `ease-in` on entering UI, `scale(0)`, or layout-property transitions (`width`/`height`/`top`/`left`).
5. **CSS Logical Properties, BiDi & Persian Orthography:** For RTL/Persian UIs, strictly use logical properties (`ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`, `margin-inline-*`, `padding-inline-*`) and avoid `row-reverse` double-flips. Force `dir="ltr"` on emails, URLs, phones, OTPs, IBANs, and code tokens. Never apply `italic` or positive `letter-spacing` to Persian text; always use proper Persian `ی`/`ک`, ZWNJ (`\u200C`), Persian punctuation (`، ؛ ؟ «»`), and natural non-bureaucratic Persian.
6. **Contrast & A11y:** Maintain ≥4.5:1 text contrast, visible `:focus-visible` rings, ≥44×44px touch targets on mobile, and `prefers-reduced-motion: reduce` support.
