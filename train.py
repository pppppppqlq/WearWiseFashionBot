import os
import torch
import torch.nn as nn
from torchvision import models, transforms
from torch.utils.data import DataLoader
from torchvision.datasets import ImageFolder


# Папка с датасетом
DATASET_PATH = "dataset"

# Папка для сохранения модели
SAVE_PATH = "models/fashion_model.pth"

# Классы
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


# Трансформации для обучения
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])


def train():
    if not os.path.exists(DATASET_PATH):
        print("❌ Нет папки dataset/. Добавь туда папки классов.")
        return

    print("📁 Загружаю датасет...")
    dataset = ImageFolder(DATASET_PATH, transform=transform)
    dataloader = DataLoader(dataset, batch_size=16, shuffle=True)

    print("📦 Загружаю ResNet50...")
    model = models.resnet50(weights=models.ResNet50_Weights.IMAGENET1K_V1)

    # Меняем последний слой под свои классы
    model.fc = nn.Linear(model.fc.in_features, len(LABELS))

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)

    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.0001)

    print("🚀 Начинаю обучение...")
    epochs = 5

    for epoch in range(epochs):
        model.train()
        total_loss = 0

        for images, labels in dataloader:
            images = images.to(device)
            labels = labels.to(device)

            optimizer.zero_grad()
            outputs = model(images)

            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            total_loss += loss.item()

        print(f"Epoch {epoch+1}/{epochs}, loss: {total_loss:.4f}")

    os.makedirs("models", exist_ok=True)
    torch.save(model, SAVE_PATH)
    print(f"✅ Модель сохранена: {SAVE_PATH}")


if name == "__main__":
    train()
