
import torch

print("===== PYTORCH ENVIRONMENT CHECK =====")

print("PyTorch version:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())

if torch.cuda.is_available():

    print("GPU:", torch.cuda.get_device_name(0))
    print("CUDA version:", torch.version.cuda)

    # Simple GPU calculation
    x = torch.tensor([10, 20, 30], device="cuda")
    y = x * 2

    print("GPU calculation:", y)
    print("Device:", y.device)

else:
    print("GPU not available. CPU will be used.")

print("\nEnvironment check completed!")
