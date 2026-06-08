from io import BytesIO
from pathlib import Path

import pandas as pd
import torch
from PIL import Image

from app.config import GALLERIES
from app.gallery import GalleryCache
from app.retrieval import retrieve


class StaticModel:
    def __call__(self, tensor):
        return torch.tensor([[1.0, 0.0]])


def make_upload() -> bytes:
    image = Image.new("RGB", (24, 24), "white")
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def test_retrieval_returns_bundled_gallery_asset_url_for_result_display():
    cache = GalleryCache(
        config=GALLERIES["fei_controlled_orientation_13"],
        gallery_df=pd.DataFrame(
            [
                {
                    "id": "fei_027",
                    "photo_path": "/processed/gallery/fei_027.png",
                    "source_photo_path": "/source/27-13.jpg",
                }
            ]
        ),
        query_df=pd.DataFrame(),
        embeddings=torch.tensor([[1.0, 0.0]]),
        ids=["fei_027"],
    )

    result = retrieve(
        StaticModel(),
        cache,
        make_upload(),
        "fei_controlled_orientation_13",
        1,
    )

    candidate = result["candidates"][0]
    assert candidate["image_url"] == "/api/assets/fei_controlled_orientation_13/gallery/fei_027.png"
    assert Path(candidate["source_filename"]).name == "27-13.jpg"
