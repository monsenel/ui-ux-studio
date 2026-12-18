# UI/UX & Persian RTL Guardrails

Whenever generating, editing, or reviewing frontend UI code:

1. **Contract & Discovery First:** Check for `.agents/ui-contract.yaml` in the project root first. If it exists, follow its `UI_CONTRACT` automatically without re-asking. Only if no contract exists in the project or conversation, invoke `ui-discovery` before writing new UI code.
2. **Anti-AI-Slop Art Direction:** Never generate the generic "AI SaaS template" (dark `#090d16` background + neon emerald/purple glow + centered pill eyebrow badge above every heading + 2x2 bento w/ fake mini-charts + 3/4-col identical dark rounded cards + glowing center pricing card). Vary section structures, use daylight/paper surfaces by default unless dark mode is requested, prefer hairline dividers and typographic hierarchy over repetitive card boxes, and show real interactive specimens instead of fake mockups.
3. **UX Discipline:** Follow `ux-master-architect` standards—at most ONE primary CTA per viewport/card, all 6 UI states (Ideal, Empty, Loading, Overflow, Error, Restricted), and Undo toast instead of confirmation modals for reversible actions.
4. **CSS Logical Properties Only:** For RTL/Persian UIs, strictly use logical properties (`ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`). Ban hardcoded `ml-*`, `mr-*`, `pl-*`, `pr-*`, `left-*`, `right-*`.
5. **BiDi & Typography:** Force `dir="ltr"` on emails, URLs, phones, OTPs, IBANs, and code tokens. Never apply `italic` or positive `letter-spacing` to Persian text.
6. **Contrast & A11y:** Maintain ≥4.5:1 text contrast, visible `:focus-visible` rings, and ≥44×44px touch targets on mobile.
