from pathlib import Path
from time import perf_counter
from uuid import uuid4

import torch

from .config import RUNTIME_QUERY_DIR, get_device
from .gallery import GalleryCache
from .preprocessing import preprocess_upload_bytes


GOVERNANCE = [
    "Academic Context Only",
    "Visual similarity is not identity confirmation",
    "Human Review Required",
]


@torch.no_grad()
def retrieve(
    model,
    cache: GalleryCache,
    upload_bytes: bytes,
    gallery_id: str,
    top_k: int,
) -> dict:
    timings: dict[str, float] = {}

    start = perf_counter()
    query_tensor, preview = preprocess_upload_bytes(upload_bytes)
    timings["preprocessing"] = (perf_counter() - start) * 1000

    RUNTIME_QUERY_DIR.mkdir(parents=True, exist_ok=True)
    preview_name = f"{uuid4().hex}.png"
    preview_path = RUNTIME_QUERY_DIR / preview_name
    preview.save(preview_path)

    start = perf_counter()
    device = get_device()
    query_vector = model(query_tensor.to(device)).cpu()
    timings["resnet18_projection"] = (perf_counter() - start) * 1000

    start = perf_counter()
    similarity = (query_vector @ cache.embeddings.T).squeeze(0)
    limit = max(1, min(top_k, len(cache.ids)))
    values, indices = torch.topk(similarity, k=limit)
    timings["similarity_ranking"] = (perf_counter() - start) * 1000

    candidates = []
    for rank, (score, idx_tensor) in enumerate(zip(values.tolist(), indices.tolist()), start=1):
        row = cache.gallery_df.iloc[int(idx_tensor)]
        photo_path = Path(row["photo_path"])
        source_photo = Path(str(row.get("source_photo_path", "")))
        source_filename = source_photo.name if source_photo.name else photo_path.name
        candidates.append(
            {
                "rank": rank,
                "candidate_id": str(row["id"]),
                "visual_similarity": float(score),
                "image_url": f"/api/assets/{gallery_id}/gallery/{photo_path.name}",
                "source_filename": source_filename,
            }
        )

    return {
        "query_preview_url": f"/api/runtime/queries/{preview_name}",
        "gallery": gallery_id,
        "candidates": candidates,
        "timings_ms": timings,
        "governance": GOVERNANCE,
    }
