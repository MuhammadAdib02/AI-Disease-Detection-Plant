import os
import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

# === 1. Load Model ===
model = load_model("mobilenet_melon_final_v2.h5")

# === 2. Class Labels ===
class_labels = ['downy_mildew', 'healthy']  # Change if different

# === 3. Folder Path ===
test_image_folder = r"C:\Users\PC\Desktop\Internship\Plant Dengkil\melon\testing"
img_size = (224, 224)

# === 4. Loop Through and Show Predictions ===
supported_ext = [".jpg", ".jpeg", ".png"]
for filename in os.listdir(test_image_folder):
    if filename.lower().endswith(tuple(supported_ext)):
        file_path = os.path.join(test_image_folder, filename)

        try:
            # Load and preprocess image
            img = image.load_img(file_path, target_size=img_size)
            img_array = image.img_to_array(img)
            img_array = np.expand_dims(img_array, axis=0)
            img_array = preprocess_input(img_array)

            # Predict
            predictions = model.predict(img_array)
            predicted_class = class_labels[np.argmax(predictions)]
            confidence = float(np.max(predictions) * 100)

            # Display with prediction
            plt.imshow(img)
            plt.title(f"{filename}\n{predicted_class} ({confidence:.2f}%)", fontsize=12)
            plt.axis('off')
            plt.tight_layout()
            plt.show()

        except Exception as e:
            print(f"⚠️ Error with {filename}: {e}")
