import os
import numpy as np
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint, ReduceLROnPlateau

# === 1. Paths ===
base_path = r"C:\Users\PC\Desktop\Internship\Plant Dengkil\kale\kale_split_v3"
train_dir = os.path.join(base_path, "train")
val_dir = os.path.join(base_path, "val")
test_dir = os.path.join(base_path, "test")

# === 2. Parameters ===
img_size = (224, 224)
batch_size = 32
epochs_phase_1 = 15
epochs_phase_2 = 5

# === 3. Data Generators ===
train_datagen = ImageDataGenerator(rescale=1./255)
val_datagen = ImageDataGenerator(rescale=1./255)
test_datagen = ImageDataGenerator(rescale=1./255)

train_gen = train_datagen.flow_from_directory(
    train_dir, target_size=img_size, batch_size=batch_size, class_mode='categorical')

val_gen = val_datagen.flow_from_directory(
    val_dir, target_size=img_size, batch_size=batch_size, class_mode='categorical')

test_gen = test_datagen.flow_from_directory(
    test_dir, target_size=img_size, batch_size=batch_size, class_mode='categorical', shuffle=False)

# === 4. Class Weights (manual adjustment)
# 0: alternaria, 1: black_rot, 2: downy_mildew, 3: healthy
class_weight = {0: 1.0, 1: 1.3, 2: 1.0, 3: 0.8}

# === 5. Build Base MobileNetV2 Model ===
base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
base_model.trainable = False

x = base_model.output
x = GlobalAveragePooling2D()(x)
x = Dropout(0.4)(x)
output = Dense(train_gen.num_classes, activation='softmax')(x)
model = Model(inputs=base_model.input, outputs=output)

# === 6. Compile & Callbacks (Phase 1: Transfer Learning) ===
model.compile(optimizer=Adam(learning_rate=1e-4),
              loss='categorical_crossentropy',
              metrics=['accuracy'])

callbacks = [
    EarlyStopping(patience=5, restore_best_weights=True),
    ModelCheckpoint("mobilenet_kale_best_v4.h5", save_best_only=True),
    ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=3, verbose=1)
]

# === 7. Train Phase 1 (Frozen base) ===
history_phase1 = model.fit(
    train_gen,
    epochs=epochs_phase_1,
    validation_data=val_gen,
    callbacks=callbacks,
    class_weight=class_weight
)

# === 8. Fine-Tune Phase 2 (Unfreeze top layers of MobileNetV2) ===
base_model.trainable = True

# Optionally: freeze lower layers
for layer in base_model.layers[:80]:
    layer.trainable = False

model.compile(optimizer=Adam(learning_rate=1e-5),
              loss='categorical_crossentropy',
              metrics=['accuracy'])

history_phase2 = model.fit(
    train_gen,
    epochs=epochs_phase_2,
    validation_data=val_gen,
    callbacks=callbacks,
    class_weight=class_weight
)

# === 9. Evaluate Final Model ===
test_loss, test_acc = model.evaluate(test_gen)
print(f"\n✅ Final Test Accuracy: {test_acc * 100:.2f}%")

# === 10. Save Final Model ===
model.save("mobilenet_kale_final_v4.h5")
print("📦 Final model saved as mobilenet_kale_final_v4.h5")
