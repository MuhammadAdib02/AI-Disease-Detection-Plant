import os
import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay

# === 1. Load Your Trained Model ===
model = load_model("mobilenet_melon_final_v2.h5")  # or mobilenet_melon_best.h5 if you used checkpoint

# === 2. Set Test Directory Path ===
test_dir = r"C:\Users\PC\Desktop\Internship\Plant Dengkil\melon\split_dataset(5)\test"

# === 3. Define Image Parameters ===
img_size = (224, 224)
batch_size = 32

# === 4. Create Test Data Generator ===
test_datagen = ImageDataGenerator(rescale=1./255)
test_gen = test_datagen.flow_from_directory(
    test_dir,
    target_size=img_size,
    batch_size=batch_size,
    class_mode='categorical',
    shuffle=False  # Keep ordering for correct evaluation
)

# === 5. Make Predictions ===
y_true = test_gen.classes
y_pred_probs = model.predict(test_gen)
y_pred = np.argmax(y_pred_probs, axis=1)

# === 6. Get Class Labels ===
class_labels = list(test_gen.class_indices.keys())

# === 7. Print Classification Report ===
print("📋 Classification Report:\n")
print(classification_report(y_true, y_pred, target_names=class_labels))

# === 8. Plot Confusion Matrix ===
cm = confusion_matrix(y_true, y_pred)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=class_labels)
disp.plot(cmap='Blues', xticks_rotation=45)
plt.title("Confusion Matrix")
plt.show()
