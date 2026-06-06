from io import BytesIO

from PIL import Image, ImageDraw

from app.preprocessing import preprocess_upload_bytes


def make_test_sketch() -> bytes:
    image = Image.new("RGB", (320, 260), "white")
    draw = ImageDraw.Draw(image)
    draw.ellipse((95, 45, 225, 210), outline="black", width=6)
    draw.line((135, 120, 185, 120), fill="black", width=4)
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def test_preprocess_upload_returns_tensor_and_preview():
    tensor, preview = preprocess_upload_bytes(make_test_sketch())
    assert tuple(tensor.shape) == (1, 3, 224, 224)
    assert preview.size == (224, 224)
    assert preview.mode == "RGB"
