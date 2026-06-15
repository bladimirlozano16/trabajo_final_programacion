import argparse

from src.analysis import run_analysis
from src.config import DEFAULT_RECORD_LIMIT
from src.data_loading import download_dataset


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="SECOP II exploratory analysis")
    subparsers = parser.add_subparsers(dest="command", required=True)

    download_parser = subparsers.add_parser("download", help="Download the dataset sample")
    download_parser.add_argument(
        "--limit",
        type=int,
        default=DEFAULT_RECORD_LIMIT,
        help="Number of records to download from Datos Abiertos Colombia",
    )

    subparsers.add_parser("analyze", help="Run the full exploratory analysis")
    return parser.parse_args()


def main() -> None:
    arguments = parse_arguments()

    if arguments.command == "download":
        dataset_path = download_dataset(record_limit=arguments.limit)
        print(f"Dataset downloaded to: {dataset_path}")

    if arguments.command == "analyze":
        run_analysis()
        print("Analysis completed. Review the outputs folder.")


if __name__ == "__main__":
    main()
