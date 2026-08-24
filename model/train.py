import torch
import torch.nn as nn
import torchvision.transforms as transforms
import torchvision.models as models
from torchvision.datasets import ImageFolder
from torch.utils.data import DataLoader, random_split
import os
# ─────────────────────────────────────────
#  CONFIG — change these as needed
# ─────────────────────────────────────────
DATASET_PATH   = r"C:\Users\Riya Kansal\plantdoc\model\dataset\plantvillage\plantvillage dataset\color"       
MODEL_SAVE_PATH = "../backend/model/plantdoc_model.pth"
NUM_CLASSES    = 38
BATCH_SIZE     = 32
EPOCHS         = 3
LEARNING_RATE  = 0.001
# ─────────────────────────────────────────
# Transforms for training (with augmentation)
train_transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.RandomHorizontalFlip(),
    transforms.RandomRotation(15),
    transforms.ColorJitter(brightness=0.2, contrast=0.2),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406],
                         [0.229, 0.224, 0.225])
])
# Transforms for validation (no augmentation)
val_transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406],
                         [0.229, 0.224, 0.225])
])
# ── Load Dataset ──────────────────────────
if __name__ == '__main__':
    print("📂 Loading dataset...")
    full_dataset = ImageFolder(DATASET_PATH, transform=train_transform)
    from torch.utils.data import Subset
    import random
    indices = random.sample(range(len(full_dataset)), 10000)
    num_classes = len(full_dataset.classes)
    full_dataset = Subset(full_dataset, indices)
    train_size = int(0.8 * len(full_dataset))
    val_size   = len(full_dataset) - train_size
    train_dataset, val_dataset = random_split(full_dataset, [train_size, val_size])
    val_dataset.dataset.dataset.transform = val_transform
    train_loader = DataLoader(train_dataset, batch_size=BATCH_SIZE, shuffle=True,  num_workers=0)
    val_loader   = DataLoader(val_dataset,   batch_size=BATCH_SIZE, shuffle=False, num_workers=0)
    print(f"✅ Train: {train_size} | Val: {val_size} | Classes: {num_classes}")
    # ── Load Pretrained MobileNetV2 ───────────
    print("\n🔄 Loading MobileNetV2 (pretrained on ImageNet)...")
    model = models.mobilenet_v2(weights="IMAGENET1K_V1")
    # Freeze base feature layers (transfer learning)
    for param in model.features.parameters():
        param.requires_grad = False
    # Replace the final classifier head for our 38 classes
    model.classifier[1] = nn.Linear(1280, num_classes)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"💻 Using device: {device}")
    model = model.to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.classifier.parameters(), lr=LEARNING_RATE)
    scheduler = torch.optim.lr_scheduler.StepLR(optimizer, step_size=3, gamma=0.5)
    # ── Training Loop ─────────────────────────
    print("\n🚀 Starting training...\n")
    best_val_acc = 0.0
    for epoch in range(EPOCHS):
        # --- Train ---
        model.train()
        train_loss, train_correct = 0.0, 0
        for images, labels in train_loader:
            images, labels = images.to(device), labels.to(device)
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            train_loss    += loss.item()
            train_correct += (outputs.argmax(1) == labels).sum().item()
        # --- Validate ---
        model.eval()
        val_correct = 0
        with torch.no_grad():
            for images, labels in val_loader:
                images, labels = images.to(device), labels.to(device)
                outputs = model(images)
                val_correct += (outputs.argmax(1) == labels).sum().item()
        train_acc = 100 * train_correct / train_size
        val_acc   = 100 * val_correct   / val_size
        print(
            f"Epoch [{epoch+1:02d}/{EPOCHS}] | "
            f"Loss: {train_loss/len(train_loader):.4f} | "
            f"Train Acc: {train_acc:.2f}% | "
            f"Val Acc: {val_acc:.2f}%"
        )
        # Save best model
        if val_acc > best_val_acc:
            best_val_acc = val_acc
            os.makedirs(os.path.dirname(MODEL_SAVE_PATH), exist_ok=True)
            torch.save(model.state_dict(), MODEL_SAVE_PATH)
            print(f"   💾 Best model saved! (Val Acc: {val_acc:.2f}%)")
        scheduler.step()
    print(f"\n✅ Training complete! Best Val Accuracy: {best_val_acc:.2f}%")
    print(f"📁 Model saved to: {MODEL_SAVE_PATH}")