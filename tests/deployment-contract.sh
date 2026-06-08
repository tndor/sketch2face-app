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
