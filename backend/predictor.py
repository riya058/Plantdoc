import torch
import torchvision.transforms as transforms
import torchvision.models as models
from PIL import Image
import json
import os
# Load class labels
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "class_labels.json")) as f:
    CLASS_LABELS = json.load(f)
NUM_CLASSES = len(CLASS_LABELS)
MODEL_PATH = os.path.join(BASE_DIR, "model", "plantdoc_model.pth")
# Image preprocessing — must match training transforms
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])
def load_model():
    model = models.mobilenet_v2(weights=None)
    model.classifier[1] = torch.nn.Linear(1280, NUM_CLASSES)
    model.load_state_dict(
        torch.load(MODEL_PATH, map_location=torch.device("cpu"))
    )
    model.eval()
    return model
# Load model once at startup
model = load_model()
def predict(image: Image.Image) -> dict:
    tensor = transform(image).unsqueeze(0)  # Add batch dimension
    with torch.no_grad():
        outputs = model(tensor)
        probabilities = torch.nn.functional.softmax(outputs[0], dim=0)
        confidence, predicted_idx = torch.max(probabilities, 0)
    label = CLASS_LABELS[str(predicted_idx.item())]
    confidence_pct = round(confidence.item() * 100, 2)
    # Determine severity
    is_healthy = "healthy" in label.lower()
    if is_healthy:
        severity = "Healthy"
    elif confidence_pct > 85:
        severity = "Severe"
    elif confidence_pct > 60:
        severity = "Moderate"
    else:
        severity = "Mild"
    return {
        "disease": label,
        "confidence": confidence_pct,
        "severity": severity,
        "is_healthy": is_healthy
    }



