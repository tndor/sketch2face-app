from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse

from .config import DEFAULT_GALLERY_ID, GALLERIES, RUNTIME_QUERY_DIR, get_device, validate_asset_layout
from .gallery import build_gallery_caches, safe_asset_path, safe_source_photo_path
from .models import load_resnet18_model
from .retrieval import retrieve


@asynccontextmanager
async def lifespan(app: FastAPI):
    model, metadata = load_resnet18_model()
    app.state.model = model
    app.state.model_metadata = metadata
    app.state.gallery_caches = build_gallery_caches(model)
    yield


app = FastAPI(title="Sketch2Face Nexus API", lifespan=lifespan)


@app.get("/api/health")
def health():
    errors = validate_asset_layout()
    model_metadata = getattr(app.state, "model_metadata", {"ready": False})
    return {
        "status": "ready" if not errors and model_metadata.get("ready") else "asset_errors",
        "device": get_device(),
        "model_ready": bool(model_metadata.get("ready")),
        "loaded_gallery_count": len(getattr(app.state, "gallery_caches", {})),
        "model": model_metadata,
        "galleries": list(GALLERIES.keys()),
        "errors": errors + ([model_metadata["error"]] if model_metadata.get("error") else []),
    }


@app.get("/api/galleries")
def galleries():
    errors = validate_asset_layout()
    return {
        "default_gallery": DEFAULT_GALLERY_ID,
        "galleries": [
            {
                "id": gallery.id,
                "label": gallery.label,
                "description": gallery.description,
                "metric_summary": gallery.metric_summary,
                "ready": gallery.path.exists() and str(gallery.path) not in " ".join(errors),
            }
            for gallery in GALLERIES.values()
        ],
    }


@app.get("/api/samples")
def samples(gallery: str = DEFAULT_GALLERY_ID):
    caches = getattr(app.state, "gallery_caches", {})
    if gallery not in caches:
        raise HTTPException(status_code=404, detail="Unsupported or unloaded gallery")
    cache = caches[gallery]
    rows = cache.query_df.head(12).to_dict(orient="records")
    return {
        "gallery": gallery,
        "samples": [
            {
                "id": str(row["id"]),
                "image_url": f"/api/assets/{gallery}/queries/{Path(row['sketch_path']).name}",
                "source_filename": Path(row.get("source_sketch_path", row["sketch_path"])).name,
            }
            for row in rows
        ],
    }


@app.get("/api/assets/{gallery}/{kind}/{filename}")
def assets(gallery: str, kind: str, filename: str):
    try:
        path = safe_asset_path(gallery, kind, filename)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not path.exists():
        raise HTTPException(status_code=404, detail="Asset not found")
    return FileResponse(path)


@app.get("/api/source-photos/{gallery}/{filename}")
def source_photo(gallery: str, filename: str):
    try:
        path = safe_source_photo_path(gallery, filename)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not path.exists():
        raise HTTPException(status_code=404, detail="Source photo not found")
    return FileResponse(path)


@app.get("/api/runtime/queries/{filename}")
def runtime_query(filename: str):
    path = (RUNTIME_QUERY_DIR / filename).resolve()
    base = RUNTIME_QUERY_DIR.resolve()
    if base not in path.parents and path != base:
        raise HTTPException(status_code=400, detail="Unsafe runtime path")
    if not path.exists():
        raise HTTPException(status_code=404, detail="Runtime query not found")
    return FileResponse(path)


@app.post("/api/retrieve")
async def retrieve_route(
    file: UploadFile = File(...),
    gallery: str = Form(DEFAULT_GALLERY_ID),
    top_k: int = Form(8),
):
    model = getattr(app.state, "model", None)
    caches = getattr(app.state, "gallery_caches", {})
    if model is None:
        raise HTTPException(status_code=503, detail="Model not ready")
    if gallery not in caches:
        raise HTTPException(status_code=404, detail="Unsupported or unloaded gallery")
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Upload must be an image")
    upload_bytes = await file.read()
    try:
        return retrieve(model, caches[gallery], upload_bytes, gallery, top_k)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Retrieval failed: {exc}") from exc
