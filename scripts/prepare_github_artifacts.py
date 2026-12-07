"""Menyalin artefak hasil notebook ke format ramah-GitHub.

Jalankan dari akar repositori atau dengan ``python scripts/prepare_github_artifacts.py``.
Skrip mencari ``hasil_notebook/`` dari notebook yang baru dijalankan; saat penyusunan
awal, ia juga dapat memakai folder hasil di samping repositori ini.
"""

from __future__ import annotations

import csv
import shutil
from pathlib import Path

from openpyxl import load_workbook


REPOSITORY = Path(__file__).resolve().parents[1]
FINAL_DIRECTORY = REPOSITORY.parent
NOTEBOOK_SOURCE = REPOSITORY / "notebooks" / "Notebook_Smart_Scheduling_EV_Revisi.ipynb"

SHEETS_TO_EXPORT = {
    "Jadwal_S1": "jadwal_skenario_1.csv",
    "Jadwal_S2": "jadwal_skenario_2.csv",
    "Sensitivitas_S2": "sensitivitas_skenario_2.csv",
    "Variabel_S1": "variabel_keputusan_skenario_1.csv",
    "Variabel_S2": "variabel_keputusan_skenario_2.csv",
}

RAW_FILES = (
    "log_highs_skenario1.txt",
    "log_highs_skenario2.txt",
    "keluaran_skenario1.txt",
    "keluaran_skenario2.txt",
)


def write_sheet_as_csv(sheet, destination: Path) -> int:
    """Tulis seluruh nilai sheet, termasuk baris nol pada tabel variabel."""
    with destination.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        for row in sheet.iter_rows(values_only=True):
            writer.writerow(row)
    return sheet.max_row - 1


def main() -> None:
    for directory in (REPOSITORY / "notebooks", REPOSITORY / "data", REPOSITORY / "raw_outputs", REPOSITORY / "outputs"):
        directory.mkdir(exist_ok=True)

    result_directories = (
        REPOSITORY / "hasil_notebook",
        REPOSITORY / "notebooks" / "hasil_notebook",
        FINAL_DIRECTORY / "hasil_notebook",
    )
    raw_output_directory = next((path for path in result_directories if path.exists()), None)
    if raw_output_directory is None:
        raise FileNotFoundError(
            "Tidak menemukan hasil_notebook/. Jalankan notebook dari akar repositori terlebih dahulu."
        )

    workbook_source = raw_output_directory / "Hasil_Skenario1_Skenario2.xlsx"
    if not workbook_source.exists():
        raise FileNotFoundError(f"Workbook hasil tidak ditemukan: {workbook_source}")

    if not NOTEBOOK_SOURCE.exists():
        original_notebook = FINAL_DIRECTORY / "Notebook_Smart_Scheduling_EV_Revisi.ipynb"
        shutil.copy2(original_notebook, NOTEBOOK_SOURCE)
    shutil.copy2(workbook_source, REPOSITORY / "outputs" / workbook_source.name)

    workbook = load_workbook(workbook_source, data_only=True, read_only=True)
    for sheet_name, file_name in SHEETS_TO_EXPORT.items():
        rows = write_sheet_as_csv(workbook[sheet_name], REPOSITORY / "data" / file_name)
        print(f"{file_name}: {rows} baris data")
    workbook.close()

    for file_name in RAW_FILES:
        shutil.copy2(raw_output_directory / file_name, REPOSITORY / "raw_outputs" / file_name)
        print(f"raw_outputs/{file_name}")


if __name__ == "__main__":
    main()
