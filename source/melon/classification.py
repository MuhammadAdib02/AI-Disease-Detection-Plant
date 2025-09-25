import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, classification_report
import seaborn as sns
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# Define paths for test data
test_dir = r"C:\Users\PC\Desktop\Internship\Plant Dengkil\split_dataset\test"  # Path to test dataset

# Load the trained model
model_path = r"C:\Users\PC\Desktop\Internship\Plant Dengkil\melon_disease_model_v3.h5"  # Path to your trained model
model = load_model(model_path)

# Define test data generator
test_datagen = ImageDataGenerator(rescale=1./255)
test_generator = test_datagen.flow_from_directory(
    test_dir,
    target_size=(224, 224),
    batch_size=1,
    class_mode="categorical",
    shuffle=False
)

# Get true labels from the generator
true_labels = test_generator.classes

# Predict on test data
predictions = model.predict(test_generator, verbose=1)
predicted_classes = np.argmax(predictions, axis=1)

# Calculate confusion matrix
cm = confusion_matrix(true_labels, predicted_classes)

# Generate classification report
report = classification_report(true_labels, predicted_classes, target_names=test_generator.class_indices.keys())

# Print classification report
print(report)

# Plot confusion matrix
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=test_generator.class_indices.keys(), yticklabels=test_generator.class_indices.keys())
plt.xlabel('Predicted')
plt.ylabel('True')
plt.title('Confusion Matrix')
plt.show()
