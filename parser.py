import argparse

def get_args():
        parser = argparse.ArgumentParser(description="CSV report")

        parser.add_argument(
            "--files",
            nargs="+",
            required=True,
            help="Path to csv files"
        )

        parser.add_argument(
            "--report",
            required=True,
            help="Name of the report file"
        )

        return parser.parse_args()
