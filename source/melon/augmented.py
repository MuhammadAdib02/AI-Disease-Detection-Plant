import os
import numpy as np
import cv2
import matplotlib.pyplot as plt
from tensorflow.keras.preprocessing.image import ImageDataGenerator, img_to_array, load_img

# 📂 Define Input Path
input_image_path = r"C:\Users\PC\Desktop\Internship\Plant Dengkil\melon\melon_no_bg\anthracnose\20250226_101420.jpg"  # Path to your input image

# 🔥 Define Augmentation (Final Fix)
datagen = ImageDataGenerator(
    rotation_range=20,  # Moderate rotation to simulate various leaf angles
    zoom_range=0.3,  # Zoom slightly for diversity in leaf size
    brightness_range=[0.7, 1.3],  # Adjust brightness slightly
    shear_range=0.05,  # Slight shear to simulate distortions from disease spread
    horizontal_flip=True,  # Flip horizontally to account for various leaf orientations
    vertical_flip=True,  # Flip vertically
    width_shift_range=0.1,  # Slight horizontal shift
    height_shift_range=0.1,  # Slight vertical shift
    fill_mode="reflect"  # No artificial borders (use edge pixels)
)

# 📏 Resize While Keeping Aspect Ratio
def resize_with_aspect_ratio(image, target_size=(512, 512)):
    h, w = image.shape[:2]
    scale = min(target_size[0] / h, target_size[1] / w)
    new_size = (int(w * scale), int(h * scale))

    resized = cv2.resize(image, new_size, interpolation=cv2.INTER_AREA)

    # Add padding if needed
    delta_w = target_size[1] - new_size[0]
    delta_h = target_size[0] - new_size[1]
    top, bottom = delta_h // 2, delta_h - (delta_h // 2)
    left, right = delta_w // 2, delta_w - (delta_w // 2)

    color = [255, 255, 255]  # White padding instead of black
    padded = cv2.copyMakeBorder(resized, top, bottom, left, right, cv2.BORDER_CONSTANT, value=color)

    return padded

# 📌 Function to Auto-Crop Any Remaining White Borders
def auto_crop_white_borders(image):
    """ Auto-crops any remaining white padding. """
    gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    _, thresh = cv2.threshold(gray, 245, 255, cv2.THRESH_BINARY_INV)  # Detect white areas
    x, y, w, h = cv2.boundingRect(thresh)
    cropped_image = image[y:y+h, x:x+w]
    return cropped_image

# 📌 Function to Resize Again After Cropping
def resize_after_cropping(image, size=(512, 512)):
    return cv2.resize(image, size, interpolation=cv2.INTER_AREA)

# 🔄 Augment the Image
# Load Image
img = load_img(input_image_path)

# Convert image to array
img_array = img_to_array(img)

# Resize while keeping aspect ratio
img_resized = resize_with_aspect_ratio(img_array, (512, 512))

# Reshape for augmentation
img_resized = img_resized.reshape((1,) + img_resized.shape)

# Generate Augmented Images
aug_count = 0
aug_images = []  # List to store augmented images
for batch in datagen.flow(
    img_resized,
    batch_size=1,
    save_prefix="aug",
    save_format="jpg"
):
    # Convert batch to OpenCV format
    aug_img = batch[0].astype(np.uint8)

    # Apply final cropping to remove white padding
    aug_img = auto_crop_white_borders(aug_img)

    # Resize after cropping to maintain consistent size
    aug_img = resize_after_cropping(aug_img, (512, 512))

    # Add augmented image to the list
    aug_images.append(aug_img)

    aug_count += 1
    if aug_count >= 5:  # Generate 5 augmented images per original
        break

# Display the augmented images
fig, axes = plt.subplots(1, 5, figsize=(15, 3))
for i, ax in enumerate(axes):
    ax.imshow(aug_images[i])
    ax.axis("off")
    ax.set_title(f"Aug {i+1}")

plt.tight_layout()
plt.show()

print("✅ Image Augmentation & Resizing Completed Successfully! 🎯")
