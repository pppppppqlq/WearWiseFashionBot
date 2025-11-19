import torch
from torchvision import transforms
from PIL import Image
import os


# Классы, которые модель умеет распознавать
LABELS = [
    "tshirt",
    "shirt",
    "hoodie",
    "jacket",
    "coat",
    "jeans",
    "pants",
    "shorts",
    "skirt",
    "dress",
    "sneakers",
    "shoes",
    "boots",
    "bag",
    "accessory"
]


# Путь к модели
MODEL_PATH = "models/fashion_model.pth"


# Загрузка модели
def load_model():
    if not os.path.exists(MODEL_PATH):
        print("⚠️ WARNING: model file not found:", MODEL_PATH)
        return None

    model = torch.load(MODEL_PATH, map_location=torch.device("cpu"))
    model.eval()
    return model


model = load_model()


# Преобразования изображения
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])


# Классификация фотографии
def classify_image(image_path: str):
    if model is None:
        return "Модель отсутствует (нужно добавить models/fashion_model.pth)"

    img = Image.open(image_path).convert("RGB")
    img = transform(img).unsqueeze(0)

    with torch.no_grad():
        outputs = model(img)
        _, predicted = torch.max(outputs, 1)

    return LABELS[predicted.item()]
