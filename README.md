# Sketch2Face Nexus

Local academic demo for sketch-to-face visual similarity retrieval.

## Model

The backend uses the fine-tuned multi-dataset standardized ResNet18 checkpoint:

`backend/assets/models/best_multidataset_standardized_resnet18.pt`

The model produces normalized 128-dimensional ResNet18 projection outputs. Retrieval ranks FEI gallery photos by cosine similarity between the uploaded sketch output and cached gallery photo outputs.

## Run Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 -m uvicorn app.main:app --reload --port 8000
```

Health check:

```bash
curl http://127.0.0.1:8000/api/health
```

## Run Frontend

```bash
cd frontend
npm install
npm run dev
```

Open:

`http://127.0.0.1:5173`

## Demo Flow

1. Use the default FEI Controlled Orientation-13 gallery.
2. Select a sample sketch or upload a sketch image.
3. Review the ranked candidates under Visual Similarity.
4. Switch to FEI Centralized Mixed Pose to compare pose sensitivity.

## Ethics

This app is for Academic demonstration only. It does not confirm identity. Results must be interpreted as visual similarity candidates requiring Human Review.

## Homelab Docker Deployment

The Docker deployment keeps the large checkpoint outside Git and outside the Docker images. The repository contains both FEI galleries under `backend/assets/galleries`, and the server stores the model in a separate host folder mounted into the backend container.

On your homelab server:

```bash
sudo mkdir -p /srv/sketch2face/models
```

From your development machine, copy the checkpoint to the server:

```bash
scp backend/assets/models/best_multidataset_standardized_resnet18.pt your-user@your-server:/srv/sketch2face/models/
```

On your homelab server, clone and start the app:

```bash
git clone your-repository-url sketch2face-app
cd sketch2face-app
cp .env.example .env
docker compose up --build -d
```

Open:

`http://your-server:8080`

Verify the backend sees the mounted model and both galleries:

```bash
curl http://your-server:8080/api/health
```

Expected health response highlights:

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

If the server should use a different model folder or web port, edit `.env`:

```env
SKETCH2FACE_MODEL_DIR=/srv/sketch2face/models
SKETCH2FACE_PORT=8080
```

To update after pulling new code:

```bash
git pull
docker compose up --build -d
```
