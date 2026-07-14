#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SOURCE_DIR="$ROOT_DIR/docs_raw/docs"
TARGET_DIR="$ROOT_DIR/docs"

if ! command -v pandoc >/dev/null 2>&1; then
  echo "Error: pandoc no esta instalado. Instalar con: brew install pandoc" >&2
  exit 1
fi

if [[ ! -d "$SOURCE_DIR" ]]; then
  echo "Error: no existe $SOURCE_DIR. Ejecutar primero scripts/docx_to_md.sh" >&2
  exit 1
fi

mkdir -p "$TARGET_DIR"

for source_file in "$SOURCE_DIR"/*.md; do
  [[ -e "$source_file" ]] || continue

  base_name="$(basename "$source_file" .md)"
  target_file="$TARGET_DIR/$base_name.docx"

  echo "Convirtiendo: ${source_file#$ROOT_DIR/} -> ${target_file#$ROOT_DIR/}"
  pandoc "$source_file" \
    --from=gfm \
    --to=docx \
    --output="$target_file"
done
