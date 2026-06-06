from pydantic import BaseModel


class GalleryInfo(BaseModel):
    id: str
    label: str
    description: str
    metric_summary: str
    ready: bool


class Candidate(BaseModel):
    rank: int
    candidate_id: str
    visual_similarity: float
    image_url: str
    source_filename: str | None = None


class RetrieveResponse(BaseModel):
    query_preview_url: str
    gallery: str
    candidates: list[Candidate]
    timings_ms: dict[str, float]
    governance: list[str]
