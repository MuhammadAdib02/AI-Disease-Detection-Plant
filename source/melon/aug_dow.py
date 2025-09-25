import os
import numpy as np
from PIL import Image
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# === Your paths ===
input_folder = r"C:\Users\PC\Desktop\Internship\Plant Dengkil\melon\melon_no_bg\downy_mildew"
output_folder = r"C:\Users\PC\Desktop\Internship\Plant Dengkil\melon\aug\downy_mildew"
os.makedirs(output_folder, exist_ok=True)

# === ImageDataGenerator with augmentation settings ===
datagen = ImageDataGenerator(
    rotation_range=60,
    width_shift_range=0.3,
    height_shift_range=0.3,
    zoom_range=0.3,
    horizontal_flip=True,
    vertical_flip=True,
    fill_mode='constant',
    cval=255  # fill background with white
)

# === Function to augment and save images ===
def augment_and_save(image_path, output_folder, count=5):
    image = Image.open(image_path).convert('RGB')
    image_array = np.expand_dims(np.array(image), axis=0)
    
    base_name = os.path.splitext(os.path.basename(image_path))[0]
    
    # Save original image
    original_save_path = os.path.join(output_folder, f"{base_name}_original.jpg")
    image.save(original_save_path)

    # Generate and save augmentations
    i = 0
    for batch in datagen.flow(image_array, batch_size=1):
        aug_image = Image.fromarray(batch[0].astype('uint8'))
        aug_save_path = os.path.join(output_folder, f"{base_name}_aug{i+1}.jpg")
        aug_image.save(aug_save_path)
        i += 1
        if i >= count:
            break

# === Process all images in the folder ===
supported_ext = ['.jpg', '.jpeg', '.png']
for filename in os.listdir(input_folder):
    if any(filename.lower().endswith(ext) for ext in supported_ext):
        file_path = os.path.join(input_folder, filename)
        augment_and_save(file_path, output_folder)

print(f"\n✅ Augmentation complete. Images saved to:\n{output_folder}")
