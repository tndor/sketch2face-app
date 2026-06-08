from dataclasses import dataclass
from pathlib import Path

import torch


APP_DIR = Path(__file__).resolve().parents[1]
ASSET_DIR = APP_DIR / "assets"
MODEL_PATH = ASSET_DIR / "models" / "best_multidataset_standardized_resnet18.pt"
RUNTIME_QUERY_DIR = ASSET_DIR / "runtime" / "queries"
DEFAULT_GALLERY_ID = "fei_controlled_orientation_13"


@dataclass(frozen=True)
class GalleryConfig:
    id: str
    label: str
    description: str
    path: Path
    metric_summary: str


GALLERIES = {
    "fei_controlled_orientation_13": GalleryConfig(
        id="fei_controlled_orientation_13",
        label="FEI Controlled Orientation-13",
        description="Default 200-photo FEI gallery with consistent pose for the strongest third-dataset demo.",
        path=ASSET_DIR / "galleries" / "fei_controlled_orientation_13",
        metric_summary="FEI controlled: Recall@1 0.250, Recall@5 0.400, Recall@10 0.600, median rank 8",
    ),
    "fei_centralized": GalleryConfig(
        id="fei_centralized",
        label="FEI Centralized Mixed Pose",
        description="Comparison 200-photo FEI gallery with mixed orientations 06, 11, and 13.",
        path=ASSET_DIR / "galleries" / "fei_centralized",
        metric_summary="FEI centralized: Recall@1 0.100, Recall@5 0.400, Recall@10 0.500, median rank 11",
    ),
}


def get_device() -> str:
    return "cuda" if torch.cuda.is_available() else "cpu"


def validate_asset_layout() -> list[str]:
    errors: list[str] = []
    if not MODEL_PATH.exists():
        errors.append(f"Missing checkpoint: {MODEL_PATH}")
    for gallery in GALLERIES.values():
        if not gallery.path.exists():
            errors.append(f"Missing gallery folder: {gallery.path}")
            continue
        for filename in ["gallery_photos.csv", "query_sketches.csv"]:
            required = gallery.path / filename
            if not required.exists():
                errors.append(f"Missing gallery manifest: {required}")
        if not (gallery.path / "gallery").exists():
            errors.append(f"Missing gallery image folder: {gallery.path / 'gallery'}")
        if not (gallery.path / "queries").exists():
            errors.append(f"Missing sample query folder: {gallery.path / 'queries'}")
        if not (gallery.path / "source_photos").exists():
            errors.append(f"Missing source photo folder: {gallery.path / 'source_photos'}")
    return errors
