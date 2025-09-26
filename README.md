# 🌱 AI-Based Plant Disease Detection (Kale & Melon)

A mobile application that uses **deep learning (TensorFlow Lite)** to detect diseases in **kale** and **melon** plants from camera or gallery images.  
This project was developed during my internship as part of an AI-driven agriculture solution.

---

## 📱 APK Download

➡️ **[Download the Android App (APK)](https://drive.google.com/drive/folders/1fzyAlhUFdfQHJMV0Siw1PqIJ07O33vi6?usp=drive_link)**

> If you prefer not to download the app, you can preview screenshots in the [`images/`](images/) folder.

---

## ✨ Features
- **Real-Time Disease Detection** using on-device TensorFlow Lite models  
- **Offline Inference** – no internet required after installation  
- **Two Crop Types Supported**: Kale and Melon  
- **User-Friendly Interface** built with Flutter and integrated with a custom backend (API-ready)  
- **Confidence Score** displayed for each prediction

---

## 🛠️ Tech Stack
- **Flutter & Dart** for the mobile front-end  
- **TensorFlow Lite** models for on-device inference  
- **Android Studio** for development and packaging  
- **Python** (for model training & preprocessing, not included in APK)  

---

## 📂 Project Structure
plant-disease-detection/
│
- source/ # Python source code & TFLite models
  - kale_model.tflite
  - melon_model.tflite
│
  - images/ # App screenshots and sample detection results
  - README.md # Project documentation
  - (no dataset) # Dataset not included due to size & privacy
 
---

## 🚀 Running the App
1. **Download the APK** from the link above.
2. Transfer it to an Android device and enable *Install from Unknown Sources*.
3. Open the app and select a **Kale** or **Melon** image from your camera or gallery.
4. View the **predicted disease class** and **confidence score** instantly.

---

## 🧪 Dataset
The image datasets used to train the models are **not included** in this repository  
due to size constraints and licensing/privacy limitations.

---

## 🧩 Model Details
- Two separate TFLite models:
  - `kale_model.tflite`
  - `melon_model.tflite`
- Trained on a curated dataset of healthy and diseased leaf images.
- Optimized for mobile inference with quantization for smaller size.

---

## 📊 Results & Screenshots
Sample detection results and full app screenshots can be found in the [`images/`](images/) folder.

---

## 🔧 Development Notes
- The app can be extended to other crops by adding new TensorFlow Lite models and updating the Flutter UI.
- Backend API integration hooks are present for future cloud-based training or updates.

---

## 📜 License
This project is released under the [MIT License](LICENSE).

---
**Author:** Muhammad Adib  
**APK Download:** [Google Drive Link](https://drive.google.com/drive/folders/1fzyAlhUFdfQHJMV0Siw1PqIJ07O33vi6?usp=drive_link)
