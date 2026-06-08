# Homelab Docker Deployment Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a Docker Compose deployment path that serves Sketch2Face Nexus from one homelab port while mounting the large model checkpoint from a host folder outside Git and Docker images.

**Architecture:** Use two containers: a FastAPI backend image that includes the app and bundled FEI galleries, and an Nginx frontend image that serves the Vite build and proxies `/api` to the backend. Compose exposes only the frontend, mounts `${SKETCH2FACE_MODEL_DIR}` read-only into `/app/assets/models`, and leaves runtime query previews writable inside the backend container.

**Tech Stack:** Docker Compose, Python 3.12 slim, FastAPI/Uvicorn, Node 24 Alpine, Vite, Nginx Alpine, Bash deployment contract checks.

---

### Task 1: Deployment Contract Test

**Files:**
- Create: `tests/deployment-contract.sh`

- [ ] **Step 1: Write the failing test**

Create `tests/deployment-contract.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

required_files=(
  "docker-compose.yml"
  ".env.example"
  "backend/Dockerfile"
  "frontend/Dockerfile"
  "frontend/nginx.conf"
)

for file in "${required_files[@]}"; do
  test -f "$file" || {
    echo "Missing deployment file: $file" >&2
    exit 1
  }
done

grep -q 'SKETCH2FACE_MODEL_DIR' docker-compose.yml
grep -q '/app/assets/models:ro' docker-compose.yml
grep -q 'SKETCH2FACE_PORT:-8080' docker-compose.yml
grep -q 'backend:8000' frontend/nginx.conf
grep -q 'app.main:app' backend/Dockerfile
grep -q 'npm run build' frontend/Dockerfile
grep -q '/srv/sketch2face/models' .env.example
grep -q 'scp backend/assets/models/best_multidataset_standardized_resnet18.pt' README.md
grep -q 'docker compose up --build -d' README.md

echo "Deployment contract looks good."
```

- [ ] **Step 2: Run test to verify it fails**

Run:

```bash
bash tests/deployment-contract.sh
```

Expected: FAIL with `Missing deployment file: docker-compose.yml`.

- [ ] **Step 3: Commit failing test**

Run:

```bash
git add tests/deployment-contract.sh
git commit -m "test: add deployment contract check"
```

### Task 2: Docker And Compose Files

**Files:**
- Create: `docker-compose.yml`
- Create: `.env.example`
- Create: `backend/Dockerfile`
- Create: `backend/.dockerignore`
- Create: `frontend/Dockerfile`
- Create: `frontend/nginx.conf`
- Create: `frontend/.dockerignore`

- [ ] **Step 1: Add Compose topology**

Create `docker-compose.yml`:

```yaml
services:
  backend:
    build:
      context: ./backend
    restart: unless-stopped
    volumes:
      - ${SKETCH2FACE_MODEL_DIR:-/srv/sketch2face/models}:/app/assets/models:ro
    expose:
      - "8000"

  frontend:
    build:
      context: ./frontend
    restart: unless-stopped
    depends_on:
      - backend
    ports:
      - "${SKETCH2FACE_PORT:-8080}:80"
```

- [ ] **Step 2: Add server environment example**

Create `.env.example`:

```env
SKETCH2FACE_MODEL_DIR=/srv/sketch2face/models
SKETCH2FACE_PORT=8080
```

- [ ] **Step 3: Add backend image**

Create `backend/Dockerfile`:

```dockerfile
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update \
  && apt-get install -y --no-install-recommends libgomp1 \
  && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app
COPY assets ./assets

RUN mkdir -p /app/assets/runtime/queries

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Create `backend/.dockerignore`:

```dockerignore
.venv
__pycache__
.pytest_cache
tests
assets/models/*.pt
assets/runtime/queries/*
!assets/runtime/queries/.gitkeep
```

- [ ] **Step 4: Add frontend image and Nginx proxy**

Create `frontend/Dockerfile`:

```dockerfile
FROM node:24-alpine AS build

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

FROM nginx:1.29-alpine

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html

EXPOSE 80
```

Create `frontend/nginx.conf`:

```nginx
server {
  listen 80;
  server_name _;

  root /usr/share/nginx/html;
  index index.html;

  client_max_body_size 10m;

  location /api/ {
    proxy_pass http://backend:8000/api/;
    proxy_http_version 1.1;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
  }

  location / {
    try_files $uri $uri/ /index.html;
  }
}
```

Create `frontend/.dockerignore`:

```dockerignore
node_modules
dist
```

- [ ] **Step 5: Run contract test to verify it still fails only on README**

Run:

```bash
bash tests/deployment-contract.sh
```

Expected: FAIL because README does not yet include the homelab deployment commands.

- [ ] **Step 6: Validate Compose syntax**

Run:

```bash
docker compose config
```

Expected: PASS and rendered services include `backend` and `frontend`.

- [ ] **Step 7: Commit Docker files**

Run:

```bash
git add docker-compose.yml .env.example backend/Dockerfile backend/.dockerignore frontend/Dockerfile frontend/nginx.conf frontend/.dockerignore
git commit -m "feat: add homelab docker compose deployment"
```

### Task 3: Deployment Documentation

**Files:**
- Modify: `README.md`

- [ ] **Step 1: Add homelab deployment docs**

Append this section to `README.md`:

````markdown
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
````

- [ ] **Step 2: Run contract test to verify it passes**

Run:

```bash
bash tests/deployment-contract.sh
```

Expected: PASS with `Deployment contract looks good.`

- [ ] **Step 3: Commit docs**

Run:

```bash
git add README.md tests/deployment-contract.sh
git commit -m "docs: document homelab docker deployment"
```

### Task 4: Full Verification

**Files:**
- No file changes expected.

- [ ] **Step 1: Run backend tests**

Run:

```bash
python3 -m pytest backend/tests
```

Expected: PASS.

- [ ] **Step 2: Run frontend tests**

Run:

```bash
npm test --prefix frontend
```

Expected: PASS.

- [ ] **Step 3: Build frontend**

Run:

```bash
npm run build --prefix frontend
```

Expected: PASS.

- [ ] **Step 4: Validate Compose**

Run:

```bash
docker compose config
```

Expected: PASS.

- [ ] **Step 5: Build Docker stack if Docker is available**

Run:

```bash
docker compose build
```

Expected: PASS. If Docker is not installed or the daemon is unavailable in this environment, record that as a local verification limitation.

- [ ] **Step 6: Start stack if Docker build passes**

Run:

```bash
docker compose up -d
```

Expected: PASS.

- [ ] **Step 7: Verify health if stack starts**

Run:

```bash
curl http://127.0.0.1:8080/api/health
```

Expected: JSON includes `"status":"ready"`, `"model_ready":true`, and `"loaded_gallery_count":2`.

- [ ] **Step 8: Stop stack if it was started**

Run:

```bash
docker compose down
```

Expected: PASS.

- [ ] **Step 9: Review final diff**

Run:

```bash
git status --short
git diff --stat
```

Expected: only intentional deployment and documentation files are changed.
