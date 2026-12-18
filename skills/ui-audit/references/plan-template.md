# Self-Contained UI Improvement Plan Template

Write one file per root fix under `design-plans/<kebab-slug>.md`. Assume the executor has **zero prior conversation context**.

```markdown
# Plan: <Concise Action Title>

- **Status:** READY
- **Severity:** P0 | P1 | P2
- **Area:** UX | RTL/BiDi | A11y | Motion | Anti-Slop
- **Surface:** <Route / Component family>
- **Governing Contract:** <.agents/ui-contract.yaml / DESIGN.md / WCAG 2.2 AA / Motion Craft>

## 1. Root Problem & Evidence
- **Location:** `<exact/path/to/file.tsx:L12-L24>`
- **Observed:** <Exact current code or token behavior>
- **User Impact:** <Concrete friction, accessibility failure, RTL break, or sluggish feel>

## 2. Exact Change Specification
- **Target File(s):**
  - `<exact/path/to/file.tsx>`
- **Reuse Existing Primitives / Tokens:**
  - <Exact token/class/component names already in the repo>
- **Before:**
  ```tsx
  // exact excerpt from file
  ```
- **After:**
  ```tsx
  // exact drop-in replacement (inline exact cubic-bezier, duration, logical classes, dir="ltr", etc.)
  ```

## 3. Edge Cases & Constraints
- Preserve existing functionality and layout outside the specified scope.
- Verify RTL/LTR, `:focus-visible`, and `prefers-reduced-motion: reduce`.

## 4. Verification
1. Run `python3 <path-to>/audit-ui.py <target-file-or-dir>` and confirm 0 findings for this rule.
2. Run project build/typecheck/tests.
3. Visual / feel check (if applicable): <exact interaction to test in browser>.
```
