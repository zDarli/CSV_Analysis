import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR))

from reports.performance import build_performance_report

def test_build_performance_report_basic():
    rows = [
        {"name": "Alice", "position": "Backend Developer", "performance": "4.5"},
        {"name": "Bob", "position": "Backend Developer", "performance": "5.0"},
        {"name": "Carol", "position": "Data Scientist", "performance": "3.0"},
    ]

    result = build_performance_report(rows)

    assert result == [
        {"position": "Backend Developer", "performance": 4.75},
        {"position": "Data Scientist", "performance": 3.0},
    ]

def test_build_performance_report_sorted_desc():
    rows = [
        {"name": "A", "position": "QA", "performance": "3.0"},
        {"name": "B", "position": "Dev", "performance": "4.0"},
        {"name": "C", "position": "Dev", "performance": "2.0"},
    ]

    result = build_performance_report(rows)

    performances = [r["performance"] for r in result]
    assert performances == sorted(performances, reverse=True)