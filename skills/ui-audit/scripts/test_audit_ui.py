#!/usr/bin/env python3
"""Unit tests for UI/UX Studio static auditor (audit-ui.py)."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT_PATH = Path(__file__).with_name("audit-ui.py")
spec = importlib.util.spec_from_file_location("audit_ui", SCRIPT_PATH)
assert spec and spec.loader
audit_ui = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit_ui)


class AuditUITests(unittest.TestCase):
    def _audit(self, filename: str, content: str) -> list[dict]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            file_path = root / filename
            file_path.write_text(content, encoding="utf-8")
            return audit_ui.audit_file(file_path, root)

    def test_multiline_input_missing_dir_ltr(self) -> None:
        tsx = """
export function Form() {
  return (
    <input
      id="email"
      type="email"
      className="ps-3"
    />
  );
}
"""
        findings = self._audit("Form.tsx", tsx)
        rules = [(f["rule"], f["line"]) for f in findings]
        self.assertIn(("BIDI-INPUT", 4), rules)

    def test_multiline_input_with_dir_ltr_passes(self) -> None:
        tsx = """
export function Form() {
  return (
    <input
      id="email"
      type="email"
      dir="ltr"
      className="ps-3"
    />
  );
}
"""
        self.assertEqual(self._audit("Form.tsx", tsx), [])

    def test_multiline_img_missing_alt(self) -> None:
        tsx = """
export function Avatar() {
  return (
    <img
      src="/avatar.png"
      className="rounded-full"
    />
  );
}
"""
        findings = self._audit("Avatar.tsx", tsx)
        rules = [(f["rule"], f["line"]) for f in findings]
        self.assertIn(("A11Y-IMG", 4), rules)

    def test_raw_css_physical_properties_detected(self) -> None:
        css = """
.card {
  margin-left: 16px;
  padding-inline-start: 12px;
  text-align: right;
}
"""
        findings = self._audit("styles.css", css)
        rules = [f["rule"] for f in findings]
        self.assertEqual(rules.count("RTL-CSS-LOGICAL"), 2)

    def test_motion_defects_detected(self) -> None:
        tsx = """
export function Popover() {
  return (
    <div className="transition-all duration-200 ease-in scale-0">
      Menu
    </div>
  );
}
"""
        findings = self._audit("Popover.tsx", tsx)
        rules = {f["rule"] for f in findings}
        self.assertIn("MOTION-ALL", rules)
        self.assertIn("MOTION-SCALE-ZERO", rules)
        self.assertIn("MOTION-EASE-IN", rules)

    def test_css_layout_transition_detected(self) -> None:
        css = """
.drawer {
  transition: width 250ms ease-out;
}
"""
        findings = self._audit("drawer.css", css)
        self.assertEqual([f["rule"] for f in findings], ["MOTION-LAYOUT"])

    def test_persian_italic_and_outline_none_detected(self) -> None:
        tsx = """
export function Bad() {
  return <button className="outline-none italic">ذخیره تغییرات</button>;
}
"""
        findings = self._audit("Bad.tsx", tsx)
        rules = {f["rule"] for f in findings}
        self.assertEqual(rules, {"A11Y-FOCUS", "FA-TYPO"})

    def test_persian_orthography_and_rtl_double_flip(self) -> None:
        tsx = """
export function Notice() {
  return (
    <div className="flex flex-row-reverse">
      <p>سفارش شما ثبت شده است, آيا مطمئن هستيد?</p>
      <span>این گزینه فعال می‌باشد و در راستای بهبود است</span>
    </div>
  );
}
"""
        findings = self._audit("Notice.tsx", tsx)
        rules = {f["rule"] for f in findings}
        self.assertIn("RTL-DOUBLE-FLIP", rules)
        self.assertIn("FA-ARABIC-CHAR", rules)
        self.assertIn("FA-PUNCT", rules)
        self.assertIn("FA-AI-PROSE", rules)

    def test_clean_component_has_zero_findings(self) -> None:
        tsx = """
export function Good() {
  return (
    <button className="ms-2 transition-colors duration-150 ease-out focus-visible:ring-2">
      ذخیره تغییرات
    </button>
  );
}
"""
        self.assertEqual(self._audit("Good.tsx", tsx), [])


if __name__ == "__main__":
    unittest.main()
