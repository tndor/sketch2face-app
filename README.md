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
