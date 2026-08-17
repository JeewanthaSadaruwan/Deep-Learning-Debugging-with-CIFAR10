from torchvision.datasets import CIFAR10


train_dataset = CIFAR10(
    root="./data",
    train=True,
    download=True
)

test_dataset = CIFAR10(
    root="./data",
    train=False,
    download=True
)

print("CIFAR-10 downloaded successfully.")
print("Training samples:", len(train_dataset))
print("Test samples:", len(test_dataset))