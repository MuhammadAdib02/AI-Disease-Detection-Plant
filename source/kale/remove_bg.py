import os
from rembg import remove
from PIL import Image
import io

# List of input folders
input_folders = [
    r"C:\Users\PC\Desktop\Internship\Plant Dengkil\kale\New4",
    #r"C:\Users\PC\Desktop\Internship\Plant Dengkil\kale\alt",
    #r"C:\Users\PC\Desktop\Internship\Plant Dengkil\kale\black",
    #r"C:\Users\PC\Desktop\Internship\Plant Dengkil\kale\down"
]

# Output folder
output_root = r"C:\Users\PC\Desktop\Internship\Plant Dengkil\kale\white_bg"

def process_image(image_path, output_path):
    with open(image_path, 'rb') as i:
        input_bytes = i.read()
        output_bytes = remove(input_bytes)

    # Load the result as a transparent image
    img = Image.open(io.BytesIO(output_bytes)).convert("RGBA")

    # Create white background
    white_bg = Image.new("RGBA", img.size, (255, 255, 255, 255))
    combined = Image.alpha_composite(white_bg, img).convert("RGB")  # Convert to RGB to remove alpha

    # Save as JPG
    combined.save(output_path, format="JPEG", quality=95)

for folder in input_folders:
    class_name = os.path.basename(folder)
    output_folder = os.path.join(output_root, class_name)
    os.makedirs(output_folder, exist_ok=True)

    for filename in os.listdir(folder):
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):
            input_path = os.path.join(folder, filename)
            output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".jpg")

            try:
                process_image(input_path, output_path)
                print(f"Processed: {filename}")
            except Exception as e:
                print(f"Failed to process {filename}: {e}")
