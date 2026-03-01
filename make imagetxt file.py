import os
import random

images_path = r"E:\paper\Bangla Image Captioning\my work\flicker8k CNN+LSTM\project_with_IITian\chunks\chunk2\slited into 100\images"  
output_path = r"E:\paper\Bangla Image Captioning\my work\flicker8k CNN+LSTM\project_with_IITian\chunks\chunk2\slited into 100"

# Get all JPG filenames
all_images = sorted([f for f in os.listdir(images_path) if f.endswith(".jpg")])

# Shuffle
random.seed(42)
random.shuffle(all_images)

# Split (80/10/10)
total = len(all_images)
train_split = int(0.8 * total)
val_split = int(0.1 * total)

train_imgs = all_images[:train_split]
val_imgs = all_images[train_split:train_split + val_split]
test_imgs = all_images[train_split + val_split:]

# Save filenames to .txt
with open(os.path.join(output_path, "trainImages.txt"), "w") as f:
    for img in train_imgs:
        f.write(img + "\n")

with open(os.path.join(output_path, "valImages.txt"), "w") as f:
    for img in val_imgs:
        f.write(img + "\n")

with open(os.path.join(output_path, "testImages.txt"), "w") as f:
    for img in test_imgs:
        f.write(img + "\n")

print(" trainImages.txt, valImages.txt, and testImages.txt saved.")
