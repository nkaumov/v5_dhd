from pathlib import Path

from src.data.manifest_builder import ManifestBuilder


def test_manifest_builder_returns_dictionary() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    builder = ManifestBuilder(repo_root)

    manifest = builder.build_for_dataset("real_contour_only")

    assert manifest["dataset_name"] == "real_contour_only"
    assert "items" in manifest
    assert isinstance(manifest["items"], list)
