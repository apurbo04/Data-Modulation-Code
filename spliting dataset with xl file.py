import os
import shutil
import random
import pandas as pd
import sys

# ---- Paths ----
images_folder = r"E:\paper\Bangla Image Captioning\30k dataset\flickr 30k with EngCap\Images"
captions_excel = r"E:\paper\Bangla Image Captioning\30k dataset\flickr 30k DataSet\banglaview_CAP\banglaview_dataset.xlsx"
output_dir = r"E:\paper\Bangla Image Captioning\30k dataset\flickr 30k DataSet\Splited train test val"

# ---- Load image filenames (.jpg only) ----
images = sorted([img for img in os.listdir(images_folder) if img.lower().endswith('.jpg')])
random.shuffle(images)

# ---- Load captions from Excel ----
df = pd.read_excel(captions_excel)

# Safe print for column names (Bangla/Unicode safe)
for i, col in enumerate(df.columns):
    sys.stdout.buffer.write(f"Column {i}: {col}\n".encode('utf-8'))

# ---- Replace with your actual column names ----
filename_col = 'filename'
caption_col = 'caption'

# ---- Validate that required columns exist ----
if filename_col not in df.columns or caption_col not in df.columns:
    raise ValueError(f"Excel must contain '{filename_col}' and '{caption_col}' columns.")

# ---- Build captions dictionary: {filename: [caption1, caption2, ...]} ----
captions = {}
for _, row in df.iterrows():
    img_full = row[filename_col]
    img = img_full.split('#')[0]  # Strip #0, #1 etc.
    cap = row[caption_col]
    captions.setdefault(img, []).append(cap)


# ---- Split images into chunks ----
chunk_size = 1000
chunks = [images[i:i + chunk_size] for i in range(0, len(images), chunk_size)]

# ---- Create output structure ----
os.makedirs(output_dir, exist_ok=True)

for idx, chunk in enumerate(chunks, 1):
    chunk_path = os.path.join(output_dir, f"chunk{idx}")
    img_out = os.path.join(chunk_path, "images")
    os.makedirs(img_out, exist_ok=True)

    caption_path = os.path.join(chunk_path, "captions.txt")
    with open(caption_path, 'w', encoding='utf-8') as cap_out:
        for img in chunk:
            src_path = os.path.join(images_folder, img)
            dst_path = os.path.join(img_out, img)
            shutil.copy(src_path, dst_path)

            img_captions = captions.get(img, [])
            if not img_captions:
                print(f"[WARNING] No captions found for image {img}")
            for cap in img_captions:
                cap_out.write(f"{img}\t{cap}\n")

    print(f"[INFO] Chunk {idx} created with {len(chunk)} images.")

print("\n[INFO] All chunks created successfully!")
