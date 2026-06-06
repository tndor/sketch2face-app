import torch
import torch.nn as nn
import torch.nn.functional as F
from torchvision import models

from .config import MODEL_PATH, get_device


PROJECTION_DIM = 128


class ResNet18ProjectionEncoder(nn.Module):
    def __init__(self, projection_dim: int = PROJECTION_DIM):
        super().__init__()
        backbone = models.resnet18(weights=None)
        feature_dim = backbone.fc.in_features
        backbone.fc = nn.Identity()
        self.backbone = backbone
        self.projection = nn.Sequential(
            nn.Linear(feature_dim, feature_dim),
            nn.ReLU(inplace=True),
            nn.Linear(feature_dim, projection_dim),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        features = self.backbone(x)
        projected = self.projection(features)
        return F.normalize(projected, p=2, dim=1)


def load_resnet18_model() -> tuple[ResNet18ProjectionEncoder | None, dict]:
    if not MODEL_PATH.exists():
        return None, {"ready": False, "error": f"Missing checkpoint: {MODEL_PATH}"}
    device = get_device()
    model = ResNet18ProjectionEncoder().to(device)
    checkpoint = torch.load(MODEL_PATH, map_location=device)
    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()
    metadata = {
        "ready": True,
        "checkpoint": str(MODEL_PATH),
        "epoch": checkpoint.get("epoch"),
        "device": device,
        "projection_dim": PROJECTION_DIM,
    }
    return model, metadata
