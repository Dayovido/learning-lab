"""Train a small CNN on EuroSAT RGB (10 land-cover classes from Sentinel-2).

Usage:
    python train.py --smoke            # quick check with random data
    python train.py --epochs 5         # real run (downloads EuroSAT)
    python train.py --epochs 5 --plot  # also save a confusion matrix
"""
import argparse
import time

import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset, random_split
from torchvision import datasets, transforms

NUM_CLASSES = 10


class SmallCNN(nn.Module):
    """Three convolution blocks then a classifier. Input: 3 x 64 x 64."""

    def __init__(self, in_channels: int = 3, num_classes: int = NUM_CLASSES):
        super().__init__()

        def block(c_in, c_out):
            return nn.Sequential(
                nn.Conv2d(c_in, c_out, kernel_size=3, padding=1),
                nn.BatchNorm2d(c_out),
                nn.ReLU(),
                nn.MaxPool2d(2),            # halves height and width
            )

        self.features = nn.Sequential(
            block(in_channels, 32),         # 64 -> 32
            block(32, 64),                  # 32 -> 16
            block(64, 128),                 # 16 -> 8
        )
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Dropout(0.3),
            nn.Linear(128 * 8 * 8, num_classes),
        )

    def forward(self, x):
        return self.classifier(self.features(x))


def get_data(smoke: bool, batch_size: int, seed: int = 42):
    """Return train/validation/test DataLoaders and class names."""
    g = torch.Generator().manual_seed(seed)
    if smoke:
        x = torch.randn(600, 3, 64, 64)
        y = torch.randint(0, NUM_CLASSES, (600,))
        full = TensorDataset(x, y)
        classes = [f"class_{i}" for i in range(NUM_CLASSES)]
    else:
        tfm = transforms.Compose([
            transforms.ToTensor(),
            # EuroSAT RGB channel means/stds (approximate)
            transforms.Normalize([0.344, 0.380, 0.408], [0.203, 0.137, 0.116]),
        ])
        full = datasets.EuroSAT(root="data", download=True, transform=tfm)
        classes = full.classes
    n = len(full)
    n_train, n_val = int(0.7 * n), int(0.15 * n)
    train, val, test = random_split(full, [n_train, n_val, n - n_train - n_val], generator=g)
    loaders = [DataLoader(d, batch_size=batch_size, shuffle=(d is train)) for d in (train, val, test)]
    return (*loaders, classes)


def run_epoch(model, loader, loss_fn, device, optimizer=None):
    """One pass over a loader. Trains if an optimizer is given, else evaluates."""
    training = optimizer is not None
    model.train(training)
    total_loss, correct, count = 0.0, 0, 0
    with torch.set_grad_enabled(training):
        for x, y in loader:
            x, y = x.to(device), y.to(device)
            logits = model(x)
            loss = loss_fn(logits, y)
            if training:
                optimizer.zero_grad()
                loss.backward()
                optimizer.step()
            total_loss += loss.item() * len(y)
            correct += (logits.argmax(1) == y).sum().item()
            count += len(y)
    return total_loss / count, correct / count


@torch.no_grad()
def predict(model, loader, device):
    model.eval()
    ys, ps = [], []
    for x, y in loader:
        ps.append(model(x.to(device)).argmax(1).cpu())
        ys.append(y)
    return torch.cat(ys), torch.cat(ps)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--epochs", type=int, default=5)
    ap.add_argument("--batch-size", type=int, default=64)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--smoke", action="store_true", help="random data, 1 epoch")
    ap.add_argument("--plot", action="store_true", help="save confusion matrix")
    args = ap.parse_args()
    if args.smoke:
        args.epochs = 1

    torch.manual_seed(0)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Device: {device}")

    train_dl, val_dl, test_dl, classes = get_data(args.smoke, args.batch_size)
    model = SmallCNN().to(device)
    print(f"Parameters: {sum(p.numel() for p in model.parameters()):,}")
    loss_fn = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=args.lr)

    best_val = 0.0
    for epoch in range(1, args.epochs + 1):
        t0 = time.time()
        tr_loss, tr_acc = run_epoch(model, train_dl, loss_fn, device, optimizer)
        va_loss, va_acc = run_epoch(model, val_dl, loss_fn, device)
        print(f"epoch {epoch:2d} | train loss {tr_loss:.3f} acc {tr_acc:.3f} | "
              f"val loss {va_loss:.3f} acc {va_acc:.3f} | {time.time() - t0:.0f}s")
        if va_acc > best_val:
            best_val = va_acc
            torch.save(model.state_dict(), "best_model.pt")

    model.load_state_dict(torch.load("best_model.pt", map_location=device))
    _, test_acc = run_epoch(model, test_dl, loss_fn, device)
    print(f"Test accuracy (best validation model): {test_acc:.3f}")

    if args.plot:
        import matplotlib.pyplot as plt
        from sklearn.metrics import ConfusionMatrixDisplay
        y_true, y_pred = predict(model, test_dl, device)
        disp = ConfusionMatrixDisplay.from_predictions(
            y_true, y_pred, display_labels=classes, xticks_rotation=45, normalize="true",
            values_format=".2f", cmap="Greens")
        disp.figure_.set_size_inches(9, 8)
        disp.figure_.tight_layout()
        disp.figure_.savefig("confusion_matrix.png", dpi=150)
        print("Saved confusion_matrix.png")


if __name__ == "__main__":
    main()
