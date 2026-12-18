#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS=("ui-discovery" "ux-master-architect" "ui-motion-craft" "ui-audit")
RULES_FILE="${SCRIPT_DIR}/rules/AGENTS.md"
START_MARKER="<!-- ui-ux-studio:start -->"
END_MARKER="<!-- ui-ux-studio:end -->"

MODE="install"
USE_LINK=0
SKIP_RULES=0
TARGETS=()

usage() {
  cat <<'EOF'
UI/UX Studio — Multi-Harness Installer

Usage:
  ./install.sh [options] [targets...]

Targets (if none specified, auto-detects installed harnesses):
  --all            Install for all 5 harnesses (creates missing config dirs)
  --antigravity    Antigravity (via `agy plugin install` or ~/.gemini/config/plugins/ui-ux-studio)
  --opencode       OpenCode (~/.config/opencode)
  --pi             Pi / Pi Desktop (~/.pi/agent)
  --zcode          Z-Code (~/.zcode)
  --dsh            DeepSeek Harness (~/.dsh)

Options:
  --link           Symlink plugin/skills instead of copying (keeps live link to this repo)
  --no-rules       Install skills only; do not add guardrails block to AGENTS.md
  --uninstall      Remove installed skills and guardrails block from selected targets
  -h, --help       Show this help
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --all) TARGETS=("antigravity" "opencode" "pi" "zcode" "dsh") ;;
    --antigravity|--agy) TARGETS+=("antigravity") ;;
    --opencode) TARGETS+=("opencode") ;;
    --pi|--pi-desktop) TARGETS+=("pi") ;;
    --zcode|--z-code) TARGETS+=("zcode") ;;
    --dsh|--deepseek|--deepseek-harness) TARGETS+=("dsh") ;;
    --link) USE_LINK=1 ;;
    --no-rules) SKIP_RULES=1 ;;
    --uninstall) MODE="uninstall" ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage; exit 1 ;;
  esac
  shift
done

# Auto-detect installed harnesses if no target flags given
if [[ ${#TARGETS[@]} -eq 0 ]]; then
  if command -v agy >/dev/null 2>&1 || [[ -d "${HOME}/.gemini/config" ]]; then
    TARGETS+=("antigravity")
  fi
  [[ -d "${HOME}/.config/opencode" ]] && TARGETS+=("opencode")
  [[ -d "${HOME}/.pi" ]] && TARGETS+=("pi")
  [[ -d "${HOME}/.zcode" ]] && TARGETS+=("zcode")
  [[ -d "${HOME}/.dsh" ]] && TARGETS+=("dsh")

  if [[ ${#TARGETS[@]} -eq 0 ]]; then
    echo "No supported agent harness detected. Use --all or specify targets (e.g. --opencode --pi)." >&2
    exit 1
  fi
fi

# Deduplicate targets
DEDUPED=()
for t in "${TARGETS[@]}"; do
  skip=0
  for existing in "${DEDUPED[@]+"${DEDUPED[@]}"}"; do
    [[ "$existing" == "$t" ]] && skip=1 && break
  done
  [[ $skip -eq 0 ]] && DEDUPED+=("$t")
done
TARGETS=("${DEDUPED[@]}")

require_python3() {
  if ! command -v python3 >/dev/null 2>&1; then
    echo "Error: python3 is required to update AGENTS.md (or re-run with --no-rules)." >&2
    exit 1
  fi
}

upsert_agents_block() {
  local target_file="$1"
  [[ $SKIP_RULES -eq 1 ]] && return 0
  require_python3
  mkdir -p "$(dirname "$target_file")"
  touch "$target_file"

  python3 - "$target_file" "$RULES_FILE" "$START_MARKER" "$END_MARKER" <<'PY'
import sys, pathlib

target_path, rules_path, start, end = sys.argv[1:5]
target = pathlib.Path(target_path)
rules = pathlib.Path(rules_path).read_text(encoding="utf-8").strip()
block = f"{start}\n{rules}\n{end}\n"

content = target.read_text(encoding="utf-8") if target.exists() else ""
if start in content and end in content:
    before = content.split(start, 1)[0]
    after = content.split(end, 1)[1].lstrip("\n")
    new_content = before + block + (("\n" + after) if after else "")
else:
    sep = "\n\n" if content.strip() else ""
    new_content = content.rstrip() + sep + block

target.write_text(new_content, encoding="utf-8")
PY
}

remove_agents_block() {
  local target_file="$1"
  [[ ! -f "$target_file" ]] && return 0
  require_python3

  python3 - "$target_file" "$START_MARKER" "$END_MARKER" <<'PY'
import sys, pathlib

target_path, start, end = sys.argv[1:4]
target = pathlib.Path(target_path)
content = target.read_text(encoding="utf-8")
if start in content and end in content:
    before = content.split(start, 1)[0].rstrip()
    after = content.split(end, 1)[1].lstrip()
    parts = [p for p in (before, after) if p]
    target.write_text(("\n\n".join(parts) + "\n") if parts else "", encoding="utf-8")
PY
}

install_skills_dir() {
  local skills_dir="$1"
  mkdir -p "$skills_dir"
  for skill in "${SKILLS[@]}"; do
    local src="${SCRIPT_DIR}/skills/${skill}"
    local dst="${skills_dir}/${skill}"
    rm -rf "$dst"
    if [[ $USE_LINK -eq 1 ]]; then
      ln -s "$src" "$dst"
    else
      cp -R "$src" "$dst"
    fi
  done
}

uninstall_skills_dir() {
  local skills_dir="$1"
  for skill in "${SKILLS[@]}"; do
    rm -rf "${skills_dir}/${skill}"
  done
}

install_antigravity() {
  local dst="${HOME}/.gemini/config/plugins/ui-ux-studio"

  if [[ $MODE == "uninstall" ]]; then
    if command -v agy >/dev/null 2>&1; then
      agy plugin uninstall ui-ux-studio || true
    fi
    rm -rf "$dst"
    echo "✔ Antigravity: uninstalled ui-ux-studio"
    return
  fi

  if [[ $USE_LINK -eq 1 ]]; then
    mkdir -p "$(dirname "$dst")"
    rm -rf "$dst"
    ln -s "${SCRIPT_DIR}" "$dst"
    echo "✔ Antigravity: linked plugin ui-ux-studio -> ${dst}"
  elif command -v agy >/dev/null 2>&1; then
    agy plugin install "${SCRIPT_DIR}"
    echo "✔ Antigravity: installed plugin ui-ux-studio"
  else
    mkdir -p "$(dirname "$dst")"
    rm -rf "$dst"
    cp -R "${SCRIPT_DIR}" "$dst"
    rm -rf "${dst}/.git"
    echo "✔ Antigravity: installed plugin ui-ux-studio -> ${dst}"
  fi
}

install_standard() {
  local label="$1"
  local skills_dir="$2"
  local agents_md="$3"

  if [[ $MODE == "uninstall" ]]; then
    uninstall_skills_dir "$skills_dir"
    remove_agents_block "$agents_md"
    echo "✔ ${label}: uninstalled skills & guardrails"
  else
    install_skills_dir "$skills_dir"
    upsert_agents_block "$agents_md"
    if [[ $SKIP_RULES -eq 1 ]]; then
      echo "✔ ${label}: installed skills -> ${skills_dir}"
    else
      echo "✔ ${label}: installed skills -> ${skills_dir} (+ guardrails in ${agents_md})"
    fi
  fi
}

for target in "${TARGETS[@]}"; do
  case "$target" in
    antigravity)
      install_antigravity
      ;;
    opencode)
      install_standard "OpenCode" "${HOME}/.config/opencode/skills" "${HOME}/.config/opencode/AGENTS.md"
      ;;
    pi)
      install_standard "Pi Desktop" "${HOME}/.pi/agent/skills" "${HOME}/.pi/agent/AGENTS.md"
      ;;
    zcode)
      install_standard "Z-Code" "${HOME}/.zcode/skills" "${HOME}/.zcode/AGENTS.md"
      ;;
    dsh)
      install_standard "DeepSeek Harness" "${HOME}/.dsh/skills" "${HOME}/.dsh/AGENTS.md"
      ;;
  esac
done
