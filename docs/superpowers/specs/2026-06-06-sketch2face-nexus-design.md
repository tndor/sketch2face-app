# Sketch2Face Nexus Design

Date: 2026-06-06

## Goal

Build a polished local demo app for Sketch2Face Nexus: a frontend and backend that run the real best ResNet18 retrieval model and present sketch-to-face retrieval in a cinematic academic analyst console.

The two highest-priority outcomes are:

- The fine-tuned ResNet18 model runs reliably against real FEI gallery assets.
- The frontend feels very impressive, with high-energy animations and correct image rendering for uploaded sketches and ranked photo candidates.

## Source Research

The app uses the best model identified by the adjacent research project:

`/home/tndor/Documents/Work/Classwork/semester-4/main-challenge/data/outputs/multidataset_standardized_resnet18/models/best_multidataset_standardized_resnet18.pt`

This checkpoint is the multi-dataset standardized ResNet18 model trained on CUFSF and FS2K. Research notes report:

- CUFSF test: Recall@1 0.389, Recall@5 0.745, Recall@10 0.879, MRR 0.544, median rank 2.
- FS2K held-out test: Recall@1 0.655, Recall@5 0.902, Recall@10 0.946, MRR 0.769, median rank 1.
- FEI centralized 200-photo gallery: Recall@1 0.100, Recall@5 0.400, Recall@10 0.500, MRR 0.219, median rank 11.
- FEI controlled orientation-13 200-photo gallery: Recall@1 0.250, Recall@5 0.400, Recall@10 0.600, MRR 0.343, median rank 8.

The FEI controlled orientation-13 gallery is the default demo gallery because it is the cleanest third-dataset live retrieval demonstration. The centralized FEI gallery remains available to demonstrate pose sensitivity.

## Architecture

Use a local two-service architecture:

- `backend/`: FastAPI app for model loading, preprocessing, feature-vector computation, retrieval, and image serving.
- `frontend/`: React/Vite app for the cinematic analyst console.

The app is optimized for local university presentation use. It should have clean boundaries, but v1 does not include Docker, authentication, cloud deployment, user accounts, or a database.

## Model And Assets

The app should be self-contained at runtime.

Copy the checkpoint into:

`backend/assets/models/best_multidataset_standardized_resnet18.pt`

Copy standardized FEI gallery assets into app-local folders:

- `backend/assets/galleries/fei_controlled_orientation_13/`
- `backend/assets/galleries/fei_centralized/`

Each gallery folder should include:

- `gallery_photos.csv`
- `query_sketches.csv`
- `gallery/` standardized photo images
- `queries/` standardized sample sketch images

The backend will fail clearly if required assets are missing, with messages that name the missing file or folder.

## Retrieval Pipeline

The backend uses the notebook 04 model architecture:

- ResNet18 backbone.
- Projection head.
- Normalized 128-dimensional ResNet18 projection output.

Request flow:

1. User uploads a sketch image.
2. Backend standardizes the sketch for model input.
3. Backend runs the sketch through the fine-tuned ResNet18 projection model.
4. Backend compares the sketch feature vector against cached gallery photo feature vectors from the selected FEI gallery.
5. Backend ranks candidates by cosine similarity, implemented as dot product between normalized ResNet18 outputs.
6. Backend returns the top-K ranked candidates, scores, timing details, and a processed query preview.

The gallery photo feature vectors are computed once at backend startup and cached in memory for fast retrieval.

## Preprocessing

For uploaded sketches, reuse the research preprocessing pattern:

- Open image with Pillow and convert to RGB.
- Compute grayscale content bounding box.
- Crop to a square region centered on detected content.
- Resize to 224 x 224.
- Convert to grayscale.
- Apply autocontrast.
- Apply stronger sketch contrast.
- Convert to RGB for the ResNet18 input transform.
- Apply the evaluation transform: resize 224 x 224, tensor conversion, ImageNet normalization.

The backend returns a processed preview image so the frontend can show exactly what went into the model.

## Backend API

`GET /api/health`

Returns model status, device, checkpoint readiness, loaded galleries, asset readiness, and startup errors if any.

`GET /api/galleries`

Returns available galleries. Controlled orientation-13 is the default. Centralized is available as a comparison gallery.

`GET /api/samples?gallery=...`

Returns sample FEI query sketches for demo intake.

`POST /api/retrieve`

Accepts multipart upload plus:

- `gallery`: selected gallery id.
- `top_k`: number of ranked candidates to return.

Returns:

- Processed query preview URL.
- Selected gallery.
- Candidate list with retrieval rank, candidate ID, visual similarity score, image URL, and source filename where available.
- Timing breakdown for preprocessing, ResNet18 query projection, and similarity ranking.
- Governance labels and academic context text.

`GET /api/assets/{gallery}/{kind}/{filename}`

Serves gallery and query images from app-local assets. Asset serving must prevent path traversal.

## Frontend Experience

The frontend is the first screen; no marketing landing page.

Layout:

- Left intake rail for gallery selection, sample sketch selection, upload, and query preview.
- Central retrieval matrix for top-K candidate cards.
- Right dossier/governance panel for selected candidate metrics and ethical context.
- Bottom technical timeline for preprocessing and ResNet18 retrieval stages.

Visual direction:

- Cinematic intelligence dashboard style.
- Dark navy/black base with glass panels and cyan/ice accents.
- Inter for UI and JetBrains Mono for technical/data labels.
- High-energy transitions, light sweeps, scanning lines, progress rings, and staged result reveal.
- No law-enforcement language or confirmation language.

Required terminology:

- Visual Similarity
- Candidate ID
- Retrieval Rank
- Academic Context Only
- Human Review Required

Forbidden terminology:

- Suspect
- Criminal
- Target Locked
- Match Confirmed

Image rendering requirements:

- Uploaded sketch and candidate photos render in fixed aspect containers.
- Use object-fit containment so faces are not cropped.
- Provide high-resolution preview behavior for candidate inspection.
- Use loading skeletons while images are fetching.
- Avoid text or overlays that hide facial content.

## Error Handling

Backend errors should be explicit and actionable:

- Missing checkpoint.
- Missing gallery manifest.
- Missing gallery image.
- Invalid image upload.
- Unsupported gallery id.
- Model not ready.

Frontend should surface these as polished console states, not raw stack traces.

## Testing And Verification

Backend verification:

- Health endpoint returns loaded model and gallery readiness.
- Gallery endpoint lists controlled and centralized galleries.
- Retrieval endpoint works with a sample FEI sketch.
- Asset endpoint serves gallery and query images safely.

Frontend verification:

- Production build succeeds.
- Upload intake renders the original and processed preview.
- Controlled and centralized gallery switch works.
- Candidate images render without cropping facial content.
- Animated retrieval reveal does not break layout at desktop and smaller widths.

End-to-end local demo verification:

- Start backend.
- Start frontend.
- Run a sample sketch retrieval using controlled orientation-13.
- Switch to centralized gallery and run the same query to compare ranking behavior.

## Out Of Scope For V1

- Browser drawing pad.
- Docker or cloud deployment.
- Database persistence.
- Authentication.
- User accounts.
- Batch evaluation UI.
- Retraining or fine-tuning from the app.
- Law-enforcement-style workflows or language.

