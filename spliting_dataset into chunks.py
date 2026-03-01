import os
import shutil
import random

# Paths
images_folder = r"E:\paper\Bangla Image Captioning\my work\flicker8k CNN+LSTM\project_with_IITian\chunks\chunk2\images"
captions_file = r"E:\paper\Bangla Image Captioning\my work\flicker8k CNN+LSTM\project_with_IITian\chunks\chunk2\captions.txt"
output_dir = r"E:\paper\Bangla Image Captioning\my work\flicker8k CNN+LSTM\project_with_IITian\New folder"

# Load image list
images = sorted([img for img in os.listdir(images_folder) if img.endswith('.jpg')])
random.shuffle(images)

# Load captions
captions = {}
with open(captions_file, 'r', encoding='utf-8') as f:
    for line in f:
        img = line.split('\t')[0].split('#')[0]
        captions.setdefault(img, []).append(line.strip())

# Split images into 1000-image chunks
chunk_size = 100
chunks = [images[i:i+chunk_size] for i in range(0, len(images), chunk_size)]

# Create output
os.makedirs(output_dir, exist_ok=True)
for idx, chunk in enumerate(chunks, 1):
    chunk_path = os.path.join(output_dir, f"chunk{idx}")
    img_out = os.path.join(chunk_path, "images")
    os.makedirs(img_out, exist_ok=True)

    with open(os.path.join(chunk_path, "captions.txt"), 'w', encoding='utf-8') as cap_out:
        for img in chunk:
            shutil.copy(os.path.join(images_folder, img), os.path.join(img_out, img))
            for cap in captions.get(img, []):
                cap_out.write(cap + "\n")

print("✅ Chunks created successfully.")
