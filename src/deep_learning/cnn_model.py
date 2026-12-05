
import torch
import torch.nn as nn


class LungCancerCNN(nn.Module):

    def __init__(self, num_classes=3):
        super().__init__()

        # Feature extraction layers
        self.features = nn.Sequential(

            # Block 1
            nn.Conv2d(3, 32, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),

            # Block 2
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),

            # Block 3
            nn.Conv2d(64, 128, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2)
        )

        # Reduce feature map size
        self.pool = nn.AdaptiveAvgPool2d((1, 1))

        # Classification layers
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Dropout(0.3),
            nn.Linear(128, num_classes)
        )

    def forward(self, x):

        x = self.features(x)
        x = self.pool(x)
        x = self.classifier(x)

        return x


# Test the CNN
if __name__ == "__main__":

    device = torch.device(
        "cuda" if torch.cuda.is_available() else "cpu"
    )

    model = LungCancerCNN(num_classes=3).to(device)

    sample = torch.randn(16, 3, 224, 224).to(device)

    output = model(sample)

    print("===== CNN MODEL TEST =====")
    print("Device:", device)
    print("Input shape:", sample.shape)
    print("Output shape:", output.shape)
    print("Total parameters:",
          sum(p.numel() for p in model.parameters()))

    print("\nCNN model test completed!")
