export type GalleryInfo = {
  id: string;
  label: string;
  description: string;
  metric_summary: string;
  ready: boolean;
};

export type SampleSketch = {
  id: string;
  image_url: string;
  source_filename: string;
};

export type Candidate = {
  rank: number;
  candidate_id: string;
  visual_similarity: number;
  image_url: string;
  source_filename?: string | null;
};

export type RetrieveResponse = {
  query_preview_url: string;
  gallery: string;
  candidates: Candidate[];
  timings_ms: Record<string, number>;
  governance: string[];
};
