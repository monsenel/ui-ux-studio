# UI/UX & Persian RTL Guardrails

Whenever generating, editing, or reviewing frontend UI code:

1. **Contract & Discovery First:** Check for `.agents/ui-contract.yaml` in the project root first. If it exists, follow its `UI_CONTRACT` automatically without re-asking. Only if no contract exists in the project or conversation, invoke `ui-discovery` before writing new UI code.
2. **UX Discipline:** Follow `ux-master-architect` standards—at most ONE primary CTA per viewport/card, all 6 UI states (Ideal, Empty, Loading, Overflow, Error, Restricted), and Undo toast instead of confirmation modals for reversible actions.
3. **CSS Logical Properties Only:** For RTL/Persian UIs, strictly use logical properties (`ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`). Ban hardcoded `ml-*`, `mr-*`, `pl-*`, `pr-*`, `left-*`, `right-*`.
4. **BiDi & Typography:** Force `dir="ltr"` on emails, URLs, phones, OTPs, IBANs, and code tokens. Never apply `italic` or positive `letter-spacing` to Persian text.
5. **Contrast & A11y:** Maintain ≥4.5:1 text contrast, visible `:focus-visible` rings, and ≥44×44px touch targets on mobile.
