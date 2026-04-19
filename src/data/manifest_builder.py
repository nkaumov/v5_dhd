from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

from src.data import DatasetRegistry

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    Image = None


SUPPORTED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tif", ".tiff"}


@dataclass
class ManifestItem:
    sample_id: str
    relative_image_path: str
    file_name: str
    extension: str
    file_size_bytes: int
    width: Optional[int]
    height: Optional[int]
    has_annotation: bool
    split: Optional[str]
    tags: List[str]
    notes: str


class ManifestBuilder:
    def __init__(self, repo_root: str | Path) -> None:
        self.repo_root = Path(repo_root).resolve()
        self.registry = DatasetRegistry(self.repo_root)

    def build_for_dataset(self, dataset_name: str) -> Dict[str, Any]:
        dataset = self.registry.by_name(dataset_name)
        dataset_root = self.repo_root / dataset.root_dir

        dataset_root.mkdir(parents=True, exist_ok=True)

        items = self._scan_images(dataset_root)
        manifest = {
            "dataset_name": dataset.dataset_name,
            "source_type": dataset.source_type,
            "subset": dataset.subset,
            "task_types": dataset.task_types,
            "label_status": dataset.label_status,
            "generated_at_utc": datetime.now(timezone.utc).isoformat(),
            "dataset_root": str(dataset_root),
            "item_count": len(items),
            "items": [asdict(item) for item in items],
        }
        return manifest

    def write_manifest(self, dataset_name: str) -> Path:
        dataset = self.registry.by_name(dataset_name)
        manifest = self.build_for_dataset(dataset_name)
        manifest_path = self.repo_root / dataset.manifest_path
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        manifest_path.write_text(
            json_dumps_pretty(manifest),
            encoding="utf-8",
        )
        return manifest_path

    def write_manifests_for_active_datasets(self) -> List[Path]:
        output_paths: List[Path] = []
        for dataset in self.registry.list_active():
            output_paths.append(self.write_manifest(dataset.dataset_name))
        return output_paths

    def _scan_images(self, dataset_root: Path) -> List[ManifestItem]:
        image_paths = sorted(
            path for path in dataset_root.rglob("*")
            if path.is_file() and path.suffix.lower() in SUPPORTED_IMAGE_EXTENSIONS
        )

        items: List[ManifestItem] = []
        for index, image_path in enumerate(image_paths, start=1):
            width, height = self._try_read_image_size(image_path)
            relative_image_path = image_path.relative_to(dataset_root).as_posix()
            sample_id = f"sample_{index:05d}"

            items.append(
                ManifestItem(
                    sample_id=sample_id,
                    relative_image_path=relative_image_path,
                    file_name=image_path.name,
                    extension=image_path.suffix.lower(),
                    file_size_bytes=image_path.stat().st_size,
                    width=width,
                    height=height,
                    has_annotation=False,
                    split=None,
                    tags=[],
                    notes="",
                )
            )

        return items

    @staticmethod
    def _try_read_image_size(image_path: Path) -> tuple[Optional[int], Optional[int]]:
        if Image is None:
            return None, None

        try:
            with Image.open(image_path) as image:
                return image.width, image.height
        except Exception:
            return None, None


def json_dumps_pretty(data: Dict[str, Any]) -> str:
    import json

    return json.dumps(data, ensure_ascii=False, indent=2)
