import tensorflow as tf

# Load your Keras model
model = tf.keras.models.load_model('mobilenet_kale_best_v4.h5')

# Convert to TFLite
converter = tf.lite.TFLiteConverter.from_keras_model(model)
tflite_model = converter.convert()

# Save the converted model
with open('kale_model.tflite', 'wb') as f:
    f.write(tflite_model)
