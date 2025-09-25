import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from tkinter import Tk, filedialog

# === 1. Load Kale Disease Detection Model ===
model = load_model("mobilenet_kale_final_v4.h5")  # or "mobilenet_kale_final_v2.h5"

# === 2. Class Labels (Adjust as per your model) ===
class_labels = ['alternaria', 'black_rot', 'downy_mildew', 'healthy']
img_size = (224, 224)

# === 3. Open File Dialog to Select Image ===
root = Tk()
root.withdraw()  # Hide the root window
file_path = filedialog.askopenfilename(title="Select a leaf image to test",
                                       filetypes=[("Image files", "*.jpg *.jpeg *.png")])

if file_path:
    try:
        # Load and preprocess the selected image
        img = image.load_img(file_path, target_size=img_size)
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = preprocess_input(img_array)

        # Predict
        predictions = model.predict(img_array)
        predicted_class = class_labels[np.argmax(predictions)]
        confidence = float(np.max(predictions) * 100)

        # Show result
        plt.imshow(img)
        plt.title(f"Prediction: {predicted_class} ({confidence:.2f}%)", fontsize=14)
        plt.axis('off')
        plt.tight_layout()
        plt.show()

    except Exception as e:
        print(f"⚠️ Error: {e}")
else:
    print("❗ No image selected.")
