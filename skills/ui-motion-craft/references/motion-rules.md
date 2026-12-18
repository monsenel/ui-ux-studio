# Motion Craft Exact Values & Audit Catalog

Use these exact values in code and self-contained plans (never write vague instructions like "use a nice easing").

## 1. Approved Curves & Durations

| Role | Exact CSS Curve | Duration | Notes |
|---|---|---|---|
| **Micro-feedback** (hover, color, active press) | `cubic-bezier(0.25, 1, 0.5, 1)` (`ease-out-quart`) | `120ms–150ms` | Never animate `all`. |
| **Popovers, Dropdowns, Tooltips** | `cubic-bezier(0.22, 1, 0.36, 1)` (`ease-out-quint`) | `150ms–200ms` | `scale(0.96) → scale(1)`, `opacity: 0 → 1`, match `transform-origin` to trigger. |
| **Modals, Drawers, Sheets** | `cubic-bezier(0.22, 1, 0.36, 1)` | `200ms–280ms` | Exit can be ~20% faster than enter (`180ms–220ms`). |
| **On-screen repositioning** (tab indicator, layout shift) | `cubic-bezier(0.65, 0, 0.35, 1)` (`ease-in-out-cubic`) | `180ms–240ms` | Only when element is already visible. |
| **Spring (Framer Motion / Motion)** | `{ type: "spring", stiffness: 420, damping: 32, mass: 1 }` | Auto | Interruptible; avoid bouncy overshoot (`damping < 22`) in operational UIs. |

## 2. Common Motion Defects (P0–P2)

| Code | Severity | Defect | Exact Fix |
|---|---|---|---|
| `MOTION-ALL` | `P1` | `transition: all` / `transition-all` | Replace with explicit `transition-[transform,opacity]` or `transition-colors`. |
| `MOTION-EASE-IN` | `P1` | `ease-in` on entering/opening UI | Replace with `cubic-bezier(0.25, 1, 0.5, 1)` or `ease-out`. |
| `MOTION-SCALE-ZERO` | `P1` | `scale(0)` / `scale-0` on popover/modal enter | Start from `scale(0.96)` (`scale-95`) + `opacity: 0`. |
| `MOTION-LAYOUT` | `P1` | Animating `width`, `height`, `top`, `left`, `margin`, `padding` | Switch to `transform` / `opacity` or `grid-template-rows: 0fr → 1fr`. |
| `MOTION-REDUCED` | `P0` | Complex animations with no `prefers-reduced-motion` fallback | Add `@media (prefers-reduced-motion: reduce)` or `motion-reduce:transition-none`. |
| `MOTION-FREQ` | `P2` | Slow (`>= 250ms`) animation on 100+/day action (command palette, tab, keyboard nav) | Reduce to `0ms–100ms` or remove animation. |
