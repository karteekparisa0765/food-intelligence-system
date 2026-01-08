import json
import os

os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import clip
import torch
from PIL import Image

device = "cuda" if torch.cuda.is_available() else "cpu"

# Load model ONCE
model, preprocess = clip.load("ViT-B/32", device=device)

BASE_FOODS = ["pizza", "burger", "salad", "idli", "dosa"]
FOOD_FILE = "learned_foods.json"
CONFIDENCE_THRESHOLD = 0.60


def load_food_labels():
    if not os.path.exists(FOOD_FILE):
        return BASE_FOODS

    with open(FOOD_FILE, "r") as f:
        learned_foods = json.load(f)

    return BASE_FOODS + learned_foods


def predict_food(image_input):
    image = Image.open(image_input).convert("RGB")
    image = preprocess(image).unsqueeze(0).to(device)

    FOOD_LABELS = load_food_labels()
    text = clip.tokenize(FOOD_LABELS).to(device)

    with torch.no_grad():
        image_features = model.encode_image(image)
        text_features = model.encode_text(text)
        similarity = (image_features @ text_features.T).softmax(dim=-1)

    idx = similarity.argmax().item()
    confidence = similarity[0][idx].item()

    if confidence < CONFIDENCE_THRESHOLD:
        return "Unknown Food", round(confidence, 2)

    return FOOD_LABELS[idx], round(confidence, 2)
