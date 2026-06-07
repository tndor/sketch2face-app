from dataclasses import dataclass
from pathlib import Path

import pandas as pd
import torch
from PIL import Image

from .config import GALLERIES, GalleryConfig, get_device
from .preprocessing import eval_transform


@dataclass
class GalleryCache:
    config: GalleryConfig
    gallery_df: pd.DataFrame
    query_df: pd.DataFrame
    embeddings: torch.Tensor
    ids: list[str]


def load_gallery_tables(config: GalleryConfig) -> tuple[pd.DataFrame, pd.DataFrame]:
    gallery_df = pd.read_csv(config.path / "gallery_photos.csv", dtype={"id": str})
    query_df = pd.read_csv(config.path / "query_sketches.csv", dtype={"id": str})
    return gallery_df, query_df


@torch.no_grad()
def encode_gallery(model, config: GalleryConfig) -> GalleryCache:
    gallery_df, query_df = load_gallery_tables(config)
    device = get_device()
    vectors: list[torch.Tensor] = []
    ids: list[str] = []
    for _, row in gallery_df.iterrows():
        image_path = config.path / "gallery" / Path(row["photo_path"]).name
        if not image_path.exists():
            image_path = Path(row["photo_path"])
        image = Image.open(image_path).convert("RGB")
        tensor = eval_transform(image).unsqueeze(0).to(device)
        vectors.append(model(tensor).cpu())
        ids.append(str(row["id"]))
    embeddings = torch.cat(vectors, dim=0)
    return GalleryCache(config=config, gallery_df=gallery_df, query_df=query_df, embeddings=embeddings, ids=ids)


def build_gallery_caches(model) -> dict[str, GalleryCache]:
    if model is None:
        return {}
    return {gallery_id: encode_gallery(model, config) for gallery_id, config in GALLERIES.items()}


def safe_asset_path(gallery_id: str, kind: str, filename: str) -> Path:
    if gallery_id not in GALLERIES:
        raise ValueError("Unsupported gallery id")
    if kind not in {"gallery", "queries"}:
        raise ValueError("Unsupported asset kind")
    base = GALLERIES[gallery_id].path / kind
    candidate = (base / filename).resolve()
    resolved_base = base.resolve()
    if resolved_base not in candidate.parents and candidate != resolved_base:
        raise ValueError("Unsafe asset path")
    return candidate


def safe_source_photo_path(gallery_id: str, filename: str) -> Path:
    if gallery_id not in GALLERIES:
        raise ValueError("Unsupported gallery id")
    if Path(filename).name != filename:
        raise ValueError("Unsafe source photo path")
    gallery_df, _ = load_gallery_tables(GALLERIES[gallery_id])
    for source in gallery_df.get("source_photo_path", []):
        source_path = Path(str(source))
        if source_path.name == filename:
            return source_path.resolve()
    raise ValueError("Unsupported source photo")
