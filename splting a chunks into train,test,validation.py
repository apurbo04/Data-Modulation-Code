import os
import random
from shutil import copy2

folder_path = r"E:\Academic\32\Digital communication\sessional\Task -1\chunk30"  # ✅ update this to your actual chunk1 path
images_dir = os.path.join(folder_path, "images")
captions_file = os.path.join(folder_path, "captions.txt")

# Output dirs
output_base = os.path.join(folder_path, "split")
train_dir = os.path.join(output_base, "train")
val_dir = os.path.join(output_base, "val")
test_dir = os.path.join(output_base, "test")

# Make directories
for d in [train_dir, val_dir, test_dir]:
    os.makedirs(os.path.join(d, "images"), exist_ok=True)

# Read all image names
all_images = sorted([f for f in os.listdir(images_dir) if f.endswith(".jpg")])
random.seed(42)
random.shuffle(all_images)

# Split
total = len(all_images)
train_split = int(0.8 * total)
val_split = int(0.1 * total)

train_imgs = all_images[:train_split]
val_imgs = all_images[train_split:train_split + val_split]
test_imgs = all_images[train_split + val_split:]

splits = {
    "train": train_imgs,
    "val": val_imgs,
    "test": test_imgs
}

# Load captions
captions = {}
with open(captions_file, 'r', encoding='utf-8') as f:
    for line in f:
        img_id = line.split('\t')[0].split('#')[0]
        captions.setdefault(img_id, []).append(line.strip())

# Save images + captions
for split, img_list in splits.items():
    with open(os.path.join(output_base, f"{split}_captions.txt"), 'w', encoding='utf-8') as f:
        for img in img_list:
            # Save image
            src = os.path.join(images_dir, img)
            dst = os.path.join(output_base, split, "images", img)
            copy2(src, dst)
            # Save captions
            for cap in captions.get(img, []):
                f.write(cap + "\n")

print("Successfully split into train, val, and test sets.")
