# apps/ingestion-service/src/main.py

import argparse
import sys

from apps.ingestion_service.src.pipeline import ingestion_pipeline


def main():
    parser = argparse.ArgumentParser(description="Ingestion Service CLI")
    parser.add_argument(
        "--text",
        type=str,
        required=True,
        help="Input text to ingest",
    )

    args = parser.parse_args()

    result = ingestion_pipeline.run(args.text)

    print(result)


if __name__ == "__main__":
    main()