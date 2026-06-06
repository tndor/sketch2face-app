from io import BytesIO

import numpy as np
import torch
from PIL import Image, ImageEnhance, ImageOps
from torchvision import transforms


IMAGE_SIZE = 224

eval_transform = transforms.Compose(
    [
        transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ]
)


def content_bbox(gray: Image.Image, threshold: int = 245, pad_ratio: float = 0.20):
    arr = np.asarray(gray)
    mask = arr < threshold
    if mask.sum() < 50:
        return None
    ys, xs = np.where(mask)
    x0, x1 = xs.min(), xs.max()
    y0, y1 = ys.min(), ys.max()
    w = x1 - x0 + 1
    h = y1 - y0 + 1
    pad = int(max(w, h) * pad_ratio)
    return (
        max(0, x0 - pad),
        max(0, y0 - pad),
        min(gray.width, x1 + pad),
        min(gray.height, y1 + pad),
    )


def square_crop_box(image: Image.Image, bbox):
    w, h = image.size
    if bbox is None:
        side = min(w, h)
        x0 = (w - side) // 2
        y0 = (h - side) // 2
        return x0, y0, x0 + side, y0 + side
    x0, y0, x1, y1 = bbox
    side = max(x1 - x0, y1 - y0)
    cx = (x0 + x1) / 2
    cy = (y0 + y1) / 2
    x0 = int(round(cx - side / 2))
    y0 = int(round(cy - side / 2))
    x1 = x0 + side
    y1 = y0 + side
    if x0 < 0:
        x1 -= x0
        x0 = 0
    if y0 < 0:
        y1 -= y0
        y0 = 0
    if x1 > w:
        x0 -= x1 - w
        x1 = w
    if y1 > h:
        y0 -= y1 - h
        y1 = h
    return max(0, x0), max(0, y0), min(w, x1), min(h, y1)


def standardize_sketch(image: Image.Image) -> Image.Image:
    original = image.convert("RGB")
    gray = ImageOps.grayscale(original)
    bbox = content_bbox(gray, threshold=245, pad_ratio=0.20)
    crop = original.crop(square_crop_box(original, bbox))
    crop = ImageOps.fit(
        crop,
        (IMAGE_SIZE, IMAGE_SIZE),
        method=Image.Resampling.BICUBIC,
        centering=(0.5, 0.45),
    )
    crop_gray = ImageOps.grayscale(crop)
    crop_gray = ImageOps.autocontrast(crop_gray, cutoff=1)
    crop_gray = ImageEnhance.Contrast(crop_gray).enhance(1.15)
    return crop_gray.convert("RGB")


def preprocess_upload_bytes(data: bytes) -> tuple[torch.Tensor, Image.Image]:
    image = Image.open(BytesIO(data)).convert("RGB")
    preview = standardize_sketch(image)
    tensor = eval_transform(preview).unsqueeze(0)
    return tensor, preview
