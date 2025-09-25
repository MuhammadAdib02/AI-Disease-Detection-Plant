import os
import shutil
import random

# Set seed for reproducibility
random.seed(42)

# === Source and destination folders ===
src_dir = r"C:\Users\PC\Desktop\Internship\Plant Dengkil\kale\aug"
dest_base = r"C:\Users\PC\Desktop\Internship\Plant Dengkil\kale\kale_split_v3"

# Split ratios
train_ratio = 0.7
val_ratio = 0.15
test_ratio = 0.15

# Classes to process
classes = ['alternaria', 'black_rot', 'downy_mildew', 'healthy']

# Create destination folders
for split in ['train', 'val', 'test']:
    for cls in classes:
        os.makedirs(os.path.join(dest_base, split, cls), exist_ok=True)

# Split each class
for cls in classes:
    files = [f for f in os.listdir(os.path.join(src_dir, cls)) if f.lower().endswith(('.jpg', '.png'))]
    random.shuffle(files)

    total = len(files)
    train_end = int(total * train_ratio)
    val_end = train_end + int(total * val_ratio)

    split_files = {
        'train': files[:train_end],
        'val': files[train_end:val_end],
        'test': files[val_end:]
    }

    for split, split_list in split_files.items():
        for f in split_list:
            src_path = os.path.join(src_dir, cls, f)
            dest_path = os.path.join(dest_base, split, cls, f)
            shutil.copy2(src_path, dest_path)

print("\n✅ Dataset successfully split into train, val, and test folders.")
