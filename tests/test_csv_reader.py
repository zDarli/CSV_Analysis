import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR))
from readers.csv_reader import read_csv_files

def test_read_csv_files(tmp_path):
    file1 = tmp_path / "emp1.csv"
    file2 = tmp_path / "emp2.csv"

    file1.write_text(
        "name,position,performance\n"
        "Alice,Backend Developer,4.5\n",
        encoding="utf-8",
    )

    file2.write_text(
        "name,position,performance\n"
        "Bob,Data Scientist,3.0\n"
        "Carol,Backend Developer,5.0\n",
        encoding="utf-8",
    )

    rows = read_csv_files([str(file1), str(file2)])

    assert len(rows) == 3
    assert rows[0]["name"] == "Alice"
    assert rows[1]["position"] == "Data Scientist"
    assert rows[2]["performance"] == "5.0"
