from parser import get_args
from readers.csv_reader import read_csv_files
from reports import REPORTS
from table import print_table

def main():
    args = get_args()

    clean_files = [f for f in args.files if f.strip()]

    if not clean_files:
        print("Error: no valid file paths provided")
        exit(1)

    rows = read_csv_files(clean_files)
    if args.report not in REPORTS:
        print(f"Error: unknown report '{args.report}'. Available: {', '.join(REPORTS.keys())}")
        exit(1)

    report_func = REPORTS[args.report]

    data = report_func(rows)
    print_table(data)

if __name__ == "__main__":
    main()