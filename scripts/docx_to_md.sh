#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if ! command -v pandoc >/dev/null 2>&1; then
  echo "Error: pandoc no esta instalado. Instalar con: brew install pandoc" >&2
  exit 1
fi

convert_dir() {
  local source_dir="$1"
  local target_dir="$2"

  mkdir -p "$target_dir"

  for source_file in "$source_dir"/*.docx; do
    [[ -e "$source_file" ]] || continue

    local base_name
    base_name="$(basename "$source_file" .docx)"
    local target_file="$target_dir/$base_name.md"

    echo "Convirtiendo: ${source_file#$ROOT_DIR/} -> ${target_file#$ROOT_DIR/}"
    pandoc "$source_file" \
      --from=docx \
      --to=gfm \
      --wrap=none \
      --output="$target_file"
  done
}

convert_dir "$ROOT_DIR/docs" "$ROOT_DIR/docs_raw/docs"
convert_dir "$ROOT_DIR/fuentes" "$ROOT_DIR/docs_raw/fuentes"
