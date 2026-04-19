from __future__ import annotations

import argparse
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data import DatasetRegistry
from src.data.manifest_builder import ManifestBuilder


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate dataset manifest files.")
    parser.add_argument("--dataset", type=str, default=None, help="Single dataset name to process.")
    parser.add_argument(
        "--all-active",
        action="store_true",
        help="Generate manifests for all active datasets from the registry.",
    )
    args = parser.parse_args()

    builder = ManifestBuilder(PROJECT_ROOT)
    registry = DatasetRegistry(PROJECT_ROOT)

    if args.dataset:
        output_path = builder.write_manifest(args.dataset)
        print(f"Manifest generated: {output_path}")
        return

    if args.all_active:
        output_paths = builder.write_manifests_for_active_datasets()
        print("Generated manifests:")
        for output_path in output_paths:
            print(output_path)
        return

    print("No action selected. Use --dataset <name> or --all-active.")
    print("Available datasets:")
    for dataset in registry.list_all():
        print(f"- {dataset.dataset_name}")


if __name__ == "__main__":
    main()
