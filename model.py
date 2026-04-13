import random
from PIL import Image
from facenet_pytorch import MTCNN
import torch

device = "cuda" if torch.cuda.is_available() else "cpu"

mtcnn = MTCNN(image_size=224, device=device)

def predict_image(image_path):
    img = Image.open(image_path).convert("RGB")

    face = mtcnn(img)
    if face is None:
        return "No face detected"

    # Dummy confidence (for UI testing)
    score = random.uniform(0.4, 0.9)

    if score > 0.5:
        return f"FAKE ({score:.2f})"
    else:
        return f"REAL ({1 - score:.2f})"
