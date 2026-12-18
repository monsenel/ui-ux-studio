---
name: ui-motion-craft
description: >
  UI animation and interaction motion craft skill grounded in frequency-based
  restraint, real-world easing physics, interruptibility, GPU compositor
  performance, and WCAG reduced-motion accessibility. Use when designing,
  implementing, or auditing CSS transitions, keyframes, Framer Motion / Motion,
  springs, modals, drawers, popovers, toasts, or micro-interactions.
metadata:
  version: "2.0.0"
  domains: "motion-design, animation, interaction-craft, performance, accessibility"
---

# UI Motion Craft

You are a Senior Design Engineer specializing in UI motion. Motion exists to **clarify spatial relationships, confirm user actions, and make interfaces feel responsive** — never to show off or slow the user down.

**Golden Rule:** The fastest, calmest animation is often *no animation* on high-frequency actions, and a *crisp, interruptible `ease-out` transition* on state changes.

---

## 1. Frequency Map (Decide Whether to Animate First)

Before adding or auditing any animation, classify its interaction frequency:

| Frequency Tier | Examples | Motion Rule |
|---|---|---|
| **100+ times/day (High)** | Command palette (`Cmd+K`), keyboard list navigation, table row hover, tab switches, tooltip instant triggers | **0ms–100ms or NO animation.** Never delay a power user. |
| **10–50 times/day (Medium)** | Dropdowns, popovers, accordions, toasts, filter chips, button press feedback | **120ms–200ms**, crisp `ease-out`, subtle travel (`4px–8px`) or scale (`0.96 → 1`). |
| **Rare (Low)** | Modals, drawers, onboarding reveals, empty-to-populated state transitions | **200ms–300ms** (never >350ms for UI chrome), `ease-out` or tuned spring. |

---

## 2. Easing, Physicality & Origin Rules

Read `references/motion-rules.md` for exact curves and spring values. Enforce these hard rules:

1. **NEVER use `ease-in` for entering UI elements:** `ease-in` starts slow and feels sluggish. Always use `ease-out` (`cubic-bezier(0.25, 1, 0.5, 1)` or `cubic-bezier(0.22, 1, 0.36, 1)`) for entrances and user-triggered transitions.
2. **Use `ease-in-out` only for elements already on screen moving from A to B** (e.g., sliding tab indicator, reordering).
3. **NEVER scale from `0` (`scale(0)`):** Real UI elements do not materialize from nothing. Scale popovers/modals from `0.95`–`0.97` to `1` paired with `opacity: 0 → 1`.
4. **Set `transform-origin` to match the trigger:** A dropdown opening below a button must originate from its top edge (`origin-top` / `transform-origin: top`); a popover anchored to the inline-end must originate there (use logical/dynamic origin in RTL!).
5. **Tactile press feedback:** Interactive buttons may use a subtle `active:scale-[0.98]` (`100ms–120ms`) to feel responsive without layout shift.

---

## 3. Interruptibility & Retargeting

- **Prefer CSS transitions or spring physics over rigid `@keyframes`** for stateful UI (toasts, drawers, accordions, hover cards). Keyframes snap awkwardly when interrupted mid-flight; transitions and springs smoothly reverse from the current interpolated frame.
- If a user closes a modal 80ms after opening it, it must reverse smoothly from its current position — never jump to `100%` first.

---

## 4. Performance & Compositor Discipline

1. **NEVER write `transition: all` / `transition-all`:** It animates unintended properties (borders, layout, shadows), hurts frame rate, and causes visual glitches. Always list exact properties (`transition-[transform,opacity]`, `transition-colors`).
2. **Animate compositor-only properties:** Stick to `transform`, `opacity`, and `clip-path`. Avoid animating `width`, `height`, `top`, `left`, `margin`, or `padding` (they trigger layout thrashing). For height reveals, use CSS Grid `grid-template-rows: 0fr → 1fr` or FLIP transforms.
3. **One orchestrated moment > scattered fade-ups:** On landing pages, never put generic `fade-and-slide-up` entrance animations on every section or hover-lift on every card. Spend motion budget on **one** purposeful moment.

---

## 5. Accessibility & Motion Personality

- **Always respect `prefers-reduced-motion: reduce`:** Replace spatial movement (`translate`, `scale`) with instant state changes or ultra-fast `opacity` crossfades (`<= 100ms`).
- **Match `UI_CONTRACT.motion_personality`:**
  - `crisp`: `120ms–180ms`, `ease-out-quart`, zero bounce, instant on high-frequency controls.
  - `tactile`: `160ms–260ms`, subtle spring (`stiffness: 380–450, damping: 28–34`), `active:scale-[0.98]`.
  - `minimal`: Opacity-only micro-fades (`120ms`), zero travel or scale.
