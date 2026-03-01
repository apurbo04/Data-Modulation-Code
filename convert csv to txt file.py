import pandas as pd

# Input Excel file path
xlsx_path = r"E:\paper\Bangla Image Captioning\30k dataset\flickr 30k DataSet\banglaview_CAP\banglaview_dataset.xlsx"

# Output TXT file path
txt_path = r"E:\paper\Bangla Image Captioning\30k dataset\flickr 30k DataSet\banglaview_CAP\caption.txt"

# Read the Excel file using pandas
df = pd.read_excel(xlsx_path)  # Use `sheet_name=...` if needed

# Check column names (adjust if needed)
print("Columns:", df.columns)

# Save as TXT file with tab separation
with open(txt_path, 'w', encoding='utf-8') as txt_file:
    for index, row in df.iterrows():
        if pd.notna(row[0]) and pd.notna(row[1]):
            image_filename = str(row[0]).strip()
            caption = str(row[1]).strip()
            txt_file.write(f"{image_filename}\t{caption}\n")

print(f"Conversion complete! Saved to {txt_path}")
