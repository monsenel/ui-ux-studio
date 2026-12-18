# Anti-AI-Slop Art Direction & Two-Pass Self-Critique

Generic AI interfaces evolve in waves. Reject **both** waves of clichéd defaults and ground every visual decision in the brief's real subject matter, audience, and content.

## 1. Two Generations of AI-Slop Clichés

| AI-Slop Cliché | High-Craft Replacement |
|---|---|
| **Gen-1 Dark Neon:** `#090d16` dark canvas + neon emerald/cyan/violet glow + glowing center pricing card | Match the subject: crisp daylight/light surfaces or **matte flat dark** (`#111315`/`#181b1f`) with `1px` borders and zero glow. |
| **Gen-2 Fake Editorial:** Warm cream `#faf9f6` + serif display + terracotta accent + `1px` hairlines everywhere + artificial `01 / 02 / 03` numbering on non-sequential items | Use warm paper or hairlines only when the subject/user calls for it; use `01 / 02 / 03` **strictly for genuine sequences** (steps, timelines). |
| **Template Chrome:** Centered pill eyebrow (`● ...`) or tracked ALL-CAPS eyebrow above every heading; meta strings with `A · B · C`; `→` appended to every link/button | Rely on clear typographic scale, spacing, and plain navigation labels. Let each element encode real information. |
| **Typographic Tells:** Highlighting one word in a headline with italic or accent color; monospace font for tiny decorative labels | Give the headline a unified, confident typographic voice; reserve monospace for real code, IDs, or tabular tokens. |
| **Card-itis & Fake Mockups:** Identical `rounded-2xl border p-6` grids, `36×36` tinted icon boxes on 4-col cards, fake mini-charts/node graphs, badge soup (`AI-Powered`, `Enterprise`) | Vary section rhythms, show **real interactive specimens** (live form/calculator/sandbox) or authentic product views, and cap at 1–2 meaningful status badges per view. |
| **Scattered Entrance Motion:** Generic fade-and-slide-up on every scroll section and hover-lift on every card | Spend motion on **one** purposeful orchestrated moment or crisp user-triggered feedback (see `ui-motion-craft`). |

> **User Brief Always Wins:** If the user explicitly asks for dark mode, warm paper, or any specific style, honor their exact request while executing it with craft.

---

## 2. Mandatory Two-Pass Self-Critique (Before & After Coding)

1. **Pass 1 — Compact Design Plan (before writing code):**
   - **Palette:** 4–6 named hex values grounded in the subject.
   - **Typography:** 1–2 deliberate families, clear scale, line length ≤80ch.
   - **Layout:** 1-sentence structure + quick ASCII wireframe + alignment choice.
   - **Boldness Anchor:** Name the **ONE** memorable visual or interactive focal point; keep everything around it quiet and disciplined.
2. **Self-Critique Gate:** Ask: *"If I received a different brief tomorrow, would I produce this exact same layout and palette?"* If yes, revise the generic part and note what changed before writing code.
3. **Pass 2 — Restraint & Visual Check (after building):**
   - Apply Chanel's rule: look at the finished screen and **remove one unnecessary decoration, border, or badge**.
   - If browser/screenshot tooling is available, capture and visually inspect the rendered UI before declaring it done.
