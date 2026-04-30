import torch
import torch.nn as nn
import torch.optim as optim
import torchvision
import torchvision.transforms as transforms
import matplotlib.pyplot as plt
import os

# ======================
# Create output folder
# ======================
os.makedirs("generated_images", exist_ok=True)

# ======================
# Generator
# ======================
class Generator(nn.Module):
    def __init__(self, noise_dim):
        super(Generator, self).__init__()
        self.main = nn.Sequential(
            nn.Linear(noise_dim, 7 * 7 * 256),
            nn.ReLU(True),
            nn.Unflatten(1, (256, 7, 7)),

            nn.ConvTranspose2d(256, 128, 5, stride=1, padding=2),
            nn.BatchNorm2d(128),
            nn.ReLU(True),

            nn.ConvTranspose2d(128, 64, 5, stride=2, padding=2, output_padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(True),

            nn.ConvTranspose2d(64, 1, 5, stride=2, padding=2, output_padding=1),
            nn.Tanh()
        )

    def forward(self, x):
        return self.main(x)


# ======================
# Discriminator
# ======================
class Discriminator(nn.Module):
    def __init__(self):
        super(Discriminator, self).__init__()
        self.main = nn.Sequential(
            nn.Conv2d(1, 64, 5, stride=2, padding=2),
            nn.LeakyReLU(0.2, inplace=True),

            nn.Conv2d(64, 128, 5, stride=2, padding=2),
            nn.BatchNorm2d(128),
            nn.LeakyReLU(0.2, inplace=True),

            nn.Flatten(),
            nn.Linear(7 * 7 * 128, 1)
        )

    def forward(self, x):
        return self.main(x)


# ======================
# Hyperparameters
# ======================
NOISE_DIM = 100
BATCH_SIZE = 256
NUM_EPOCHS = 5
LR = 0.0002

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ======================
# Initialize Models
# ======================
generator = Generator(NOISE_DIM).to(device)
discriminator = Discriminator().to(device)

criterion = nn.BCEWithLogitsLoss()

generator_optimizer = optim.Adam(generator.parameters(), lr=LR, betas=(0.5, 0.999))
discriminator_optimizer = optim.Adam(discriminator.parameters(), lr=LR, betas=(0.5, 0.999))


# ======================
# Dataset
# ======================
transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize((0.5,), (0.5,))
])

train_dataset = torchvision.datasets.MNIST(
    root="./data",
    train=True,
    transform=transform,
    download=True
)

train_loader = torch.utils.data.DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,
    shuffle=True
)


# ======================
# Image Generation Function
# ======================
def generate_and_save_images(model, epoch, noise):
    model.eval()
    with torch.no_grad():
        fake_images = model(noise).cpu()

    fake_images = fake_images.view(-1, 28, 28)

    fig = plt.figure(figsize=(4, 4))
    for i in range(16):
        plt.subplot(4, 4, i + 1)
        plt.imshow(fake_images[i], cmap="gray")
        plt.axis("off")

    plt.savefig(f"generated_images/image_epoch_{epoch+1:04d}.png")
    plt.close(fig)


# Fixed noise for consistent output
fixed_noise = torch.randn(16, NOISE_DIM, device=device)


# ======================
# Training Loop
# ======================
for epoch in range(NUM_EPOCHS):
    for i, (real_images, _) in enumerate(train_loader):

        real_images = real_images.to(device)
        batch_size = real_images.size(0)

        # ======================
        # Train Discriminator
        # ======================
        discriminator_optimizer.zero_grad()

        real_labels = torch.ones(batch_size, 1, device=device)
        fake_labels = torch.zeros(batch_size, 1, device=device)

        # Real images
        real_outputs = discriminator(real_images)
        real_loss = criterion(real_outputs, real_labels)

        # Fake images
        noise = torch.randn(batch_size, NOISE_DIM, device=device)
        fake_images = generator(noise)

        fake_outputs = discriminator(fake_images.detach())
        fake_loss = criterion(fake_outputs, fake_labels)

        d_loss = real_loss + fake_loss
        d_loss.backward()
        discriminator_optimizer.step()

        # ======================
        # Train Generator
        # ======================
        generator_optimizer.zero_grad()

        fake_outputs = discriminator(fake_images)
        g_loss = criterion(fake_outputs, real_labels)

        g_loss.backward()
        generator_optimizer.step()

        # ======================
        # Logging
        # ======================
        if i % 100 == 0:
            print(f"Epoch [{epoch+1}/{NUM_EPOCHS}] "
                  f"Step [{i}/{len(train_loader)}] "
                  f"D Loss: {d_loss.item():.4f}, "
                  f"G Loss: {g_loss.item():.4f}")

    # Save generated images every epoch
    generate_and_save_images(generator, epoch, fixed_noise)


# ======================
# Save Models
# ======================
torch.save(generator.state_dict(), "generator.pth")
torch.save(discriminator.state_dict(), "discriminator.pth")

print("Training complete. Models and images saved!")