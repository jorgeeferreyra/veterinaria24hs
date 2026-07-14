#!/usr/bin/env python3
import csv
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT_DIR = Path(__file__).resolve().parents[1]
SOURCE_FILE = ROOT_DIR / "docs" / "Modelo financiero - Veterinaria 24hs.xlsx"
TARGET_DIR = ROOT_DIR / "docs_raw" / "docs" / "Modelo financiero - Veterinaria 24hs"

NS = {
    "main": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "rel": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "pkg_rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}


def column_index(cell_ref):
    letters = re.match(r"([A-Z]+)", cell_ref).group(1)
    index = 0
    for letter in letters:
        index = index * 26 + (ord(letter) - ord("A") + 1)
    return index - 1


def safe_filename(name):
    return re.sub(r'[\\/:*?"<>|]+', "-", name).strip()


def read_xml(archive, path):
    return ET.fromstring(archive.read(path))


def read_shared_strings(archive):
    if "xl/sharedStrings.xml" not in archive.namelist():
        return []

    root = read_xml(archive, "xl/sharedStrings.xml")
    strings = []
    for item in root.findall("main:si", NS):
        text_parts = [node.text or "" for node in item.findall(".//main:t", NS)]
        strings.append("".join(text_parts))
    return strings


def read_sheet_paths(archive):
    workbook = read_xml(archive, "xl/workbook.xml")
    relationships = read_xml(archive, "xl/_rels/workbook.xml.rels")

    rel_targets = {}
    for relationship in relationships.findall("pkg_rel:Relationship", NS):
        rel_id = relationship.attrib["Id"]
        target = relationship.attrib["Target"]
        rel_targets[rel_id] = f"xl/{target}" if not target.startswith("/") else target.lstrip("/")

    sheets = []
    for sheet in workbook.findall("main:sheets/main:sheet", NS):
        rel_id = sheet.attrib[f"{{{NS['rel']}}}id"]
        sheets.append((sheet.attrib["name"], rel_targets[rel_id]))
    return sheets


def read_cell_value(cell, shared_strings):
    cell_type = cell.attrib.get("t")
    value_node = cell.find("main:v", NS)
    formula_node = cell.find("main:f", NS)

    if cell_type == "inlineStr":
        return "".join(node.text or "" for node in cell.findall(".//main:t", NS))

    if value_node is None:
        if formula_node is not None and formula_node.text:
            return f"={formula_node.text}"
        return ""

    value = value_node.text or ""

    if cell_type == "s":
        index = int(value)
        return shared_strings[index] if index < len(shared_strings) else value

    if cell_type == "b":
        return "TRUE" if value == "1" else "FALSE"

    return value


def sheet_to_rows(archive, sheet_path, shared_strings):
    root = read_xml(archive, sheet_path)
    rows_by_number = {}
    max_row = 0
    max_col = 0

    for row in root.findall("main:sheetData/main:row", NS):
        row_number = int(row.attrib.get("r", max_row + 1))
        values = {}

        for cell in row.findall("main:c", NS):
            cell_ref = cell.attrib.get("r")
            if not cell_ref:
                continue

            col_index = column_index(cell_ref)
            values[col_index] = read_cell_value(cell, shared_strings)
            max_col = max(max_col, col_index)

        rows_by_number[row_number] = values
        max_row = max(max_row, row_number)

    rows = []
    for row_number in range(1, max_row + 1):
        row_values = rows_by_number.get(row_number, {})
        rows.append([row_values.get(col, "") for col in range(max_col + 1)])
    return rows


def main():
    if not SOURCE_FILE.exists():
        print(f"Error: no existe {SOURCE_FILE}", file=sys.stderr)
        return 1

    TARGET_DIR.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(SOURCE_FILE) as archive:
        shared_strings = read_shared_strings(archive)
        sheets = read_sheet_paths(archive)

        for index, (sheet_name, sheet_path) in enumerate(sheets, start=1):
            rows = sheet_to_rows(archive, sheet_path, shared_strings)
            target_file = TARGET_DIR / f"{index:02d} - {safe_filename(sheet_name)}.csv"

            print(f"Exportando: {target_file.relative_to(ROOT_DIR)}")
            with target_file.open("w", newline="", encoding="utf-8") as csv_file:
                writer = csv.writer(csv_file)
                writer.writerows(rows)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
