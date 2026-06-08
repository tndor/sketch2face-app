# Homelab Docker Deployment Design

## Summary

Add a Docker Compose deployment path for previewing Sketch2Face Nexus on a homelab server. The deployment serves the built React frontend and FastAPI backend behind one public port, loads both bundled FEI galleries from the repository, and loads the large ResNet18 checkpoint from a host-mounted model directory outside Git and outside Docker images.

## Architecture

- `docker-compose.yml` defines `frontend` and `backend` services.
- `backend` builds from `backend/Dockerfile`, installs Python dependencies, and runs Uvicorn on container port `8000`.
- `frontend` builds from `frontend/Dockerfile`, compiles the Vite app, and serves static files with Nginx on container port `80`.
- Nginx proxies `/api` requests to `backend:8000` so the frontend can keep using relative API URLs.
- The frontend is the only service exposed to the homelab network. The default host port is configured through `SKETCH2FACE_PORT`.

## Assets

- Gallery assets remain bundled in `backend/assets/galleries` and are copied into the backend image with the source code.
- The model checkpoint remains ignored by Git.
- Compose mounts `${SKETCH2FACE_MODEL_DIR}` into `/app/assets/models` as read-only.
- The expected server checkpoint path is `${SKETCH2FACE_MODEL_DIR}/best_multidataset_standardized_resnet18.pt`.
- Runtime query previews remain writable inside the backend container at `backend/assets/runtime/queries`.

## Deployment Flow

Document a server workflow that keeps the repository and model separate:

```bash
sudo mkdir -p /srv/sketch2face/models
scp backend/assets/models/best_multidataset_standardized_resnet18.pt your-user@your-server:/srv/sketch2face/models/
git clone your-repository-url sketch2face-app
cd sketch2face-app
cp .env.example .env
docker compose up --build -d
```

In the README, `your-user@your-server` and `your-repository-url` are presented as values to replace with the actual homelab SSH target and Git remote.

The `.env.example` file documents:

```env
SKETCH2FACE_MODEL_DIR=/srv/sketch2face/models
SKETCH2FACE_PORT=8080
```

## Health And Errors

- The existing `/api/health` endpoint remains the deployment readiness check.
- If the model is missing, health returns `asset_errors` with the mounted checkpoint path.
- The README includes a `curl http://<server>:<port>/api/health` verification step.
- Compose uses restart policies suitable for a preview service.

## Testing

- Build the frontend with the existing `npm run build`.
- Run backend tests with `pytest`.
- Run `docker compose config` to validate Compose syntax.
- If Docker is available locally, build and start the stack, then verify `/api/health` reports both galleries and `model_ready: true`.
