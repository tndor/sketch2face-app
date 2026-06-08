# Sketch2Face Nexus

Academic demo app for sketch-to-face visual similarity retrieval.

The app runs a React frontend and a FastAPI backend. The backend embeds a query sketch and FEI gallery photos with a fine-tuned ResNet18 model, then ranks gallery candidates by cosine similarity.

This is a research/demo tool only. It returns visual similarity candidates for human review; it does not confirm identity.

## Requirements

- Docker
- Docker Compose
- The model checkpoint:

```text
best_multidataset_standardized_resnet18.pt
```

The FEI demo galleries are included in this repository under `backend/assets/galleries`.

## Model Weights

The trained model weights are not meant to be redistributed casually.

To get the checkpoint, either:

1. Contact me for `best_multidataset_standardized_resnet18.pt`.
2. Run the separate `sketch2face-model` repository and train/export the model yourself.

The app expects the checkpoint to be available as:

```text
best_multidataset_standardized_resnet18.pt
```

inside the model directory mounted into the backend container.

## Run With Docker

1. Create a model directory on the machine that will run Docker:

```bash
sudo mkdir -p /srv/sketch2face/models
```

2. Put the checkpoint in that directory:

```bash
sudo cp best_multidataset_standardized_resnet18.pt /srv/sketch2face/models/
```

Expected path:

```text
/srv/sketch2face/models/best_multidataset_standardized_resnet18.pt
```

3. Create the local environment file:

```bash
cp .env.example .env
```

Default `.env`:

```env
SKETCH2FACE_MODEL_DIR=/srv/sketch2face/models
SKETCH2FACE_PORT=8080
```

4. Build and start the app:

```bash
docker compose up --build
```

For detached mode:

```bash
docker compose up --build -d
```

5. Open the app:

```text
http://localhost:8080
```

If you changed `SKETCH2FACE_PORT`, use that port instead.

## Verify The Backend

The frontend container proxies `/api` to the backend, so check health through the public app port:

```bash
curl http://localhost:8080/api/health
```

Expected highlights:

```json
{
  "status": "ready",
  "model_ready": true,
  "loaded_gallery_count": 2,
  "galleries": [
    "fei_controlled_orientation_13",
    "fei_centralized"
  ]
}
```

If `model_ready` is false or the status is not ready, check that the checkpoint exists in `SKETCH2FACE_MODEL_DIR` and has the exact filename above.

## Demo Flow

1. Use the default `FEI Controlled Orientation-13` gallery.
2. Select a sample sketch or upload your own sketch.
3. Run retrieval and review the ranked visual-similarity candidates.
4. Switch to `FEI Centralized Mixed Pose` to show how pose variation makes retrieval harder.

## Stop Or Update

Stop the containers:

```bash
docker compose down
```

Update after pulling new code:

```bash
git pull
docker compose up --build -d
```

View logs:

```bash
docker compose logs -f
```

## Troubleshooting

### Missing model checkpoint

The backend expects:

```text
/app/assets/models/best_multidataset_standardized_resnet18.pt
```

inside the container. Docker Compose maps this from:

```text
${SKETCH2FACE_MODEL_DIR}/best_multidataset_standardized_resnet18.pt
```

on the host.

### Port already in use

Edit `.env`:

```env
SKETCH2FACE_PORT=8081
```

Then restart:

```bash
docker compose up --build -d
```

### Permission issues with the model file

Make sure Docker can read the checkpoint:

```bash
sudo chmod 644 /srv/sketch2face/models/best_multidataset_standardized_resnet18.pt
```

## Local Development Without Docker

Docker is the recommended way to run the product demo. For development, you can still run the backend and frontend separately.

Backend:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 -m uvicorn app.main:app --reload --port 8000
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Open:

```text
http://127.0.0.1:5173
```
