import os
import shutil
import random

# 📂 Define Paths (Change to Your Augmented Dataset Path)
original_dataset = r"C:\Users\PC\Desktop\Internship\Plant Dengkil\melon\aug"   # Augmented dataset
output_base = r"C:\Users\PC\Desktop\Internship\Plant Dengkil\melon\split_dataset(5)"  # Destination for split dataset 

# ✅ Define Splitting Ratios
train_ratio = 0.7
val_ratio = 0.2
test_ratio = 0.1

# Set random seed for reproducibility
random.seed(42)

# Classes to keep (Exclude "healthy")
classes_to_keep = ["downy_mildew", "healthy"]


# Ensure output directories exist
for split in ["train", "val", "test"]:
    for class_name in classes_to_keep:
        os.makedirs(os.path.join(output_base, split, class_name), exist_ok=True)

# 🔄 Split & Copy Data
for class_name in os.listdir(original_dataset):
    if class_name not in classes_to_keep:  # Skip healthy class
        continue

    class_path = os.path.join(original_dataset, class_name)
    images = [f for f in os.listdir(class_path) if f.lower().endswith((".jpg", ".jpeg", ".png"))]

    # Shuffle dataset
    random.shuffle(images)

    # Calculate split sizes
    train_size = int(len(images) * train_ratio)
    val_size = int(len(images) * val_ratio)

    train_images = images[:train_size]
    val_images = images[train_size:train_size + val_size]
    test_images = images[train_size + val_size:]

    # Function to copy files safely
    def copy_file_safe(src, dst):
        filename, ext = os.path.splitext(dst)
        counter = 1
        while os.path.exists(dst):  # Ensure no duplicate filenames
            dst = f"{filename}_{counter}{ext}"
            counter += 1
        shutil.copy2(src, dst)  # Copy file with metadata

    # Copy images to respective folders
    for img in train_images:
        copy_file_safe(os.path.join(class_path, img), os.path.join(output_base, "train", class_name, img))

    for img in val_images:
        copy_file_safe(os.path.join(class_path, img), os.path.join(output_base, "val", class_name, img))

    for img in test_images:
        copy_file_safe(os.path.join(class_path, img), os.path.join(output_base, "test", class_name, img))

    print(f"✅ {class_name}: {len(train_images)} train, {len(val_images)} val, {len(test_images)} test images copied.")

print("🎯 Dataset Splitting Completed! Ready for Training! 🚀")
