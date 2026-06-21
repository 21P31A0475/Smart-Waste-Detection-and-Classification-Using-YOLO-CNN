# Smart Waste Detection and Classification Using YOLO-CNN

## Project Overview

Smart Waste Detection and Classification is a Deep Learning project that automatically detects and classifies different types of waste using a combination of YOLO and CNN (MobileNetV2).

The system helps improve waste management by identifying waste materials and categorizing them into recyclable and non-recyclable classes. This can be useful in smart cities, recycling plants, and automated waste segregation systems.

---

## Problem Statement

Manual waste segregation is time-consuming and prone to human error. Incorrect waste disposal can negatively impact recycling efficiency and environmental sustainability.

This project aims to automate the waste identification process using Computer Vision and Deep Learning techniques.

---

## Dataset

The dataset contains images of six waste categories:

* Cardboard
* Glass
* Metal
* Paper
* Plastic
* Trash

Images are preprocessed and resized to 160 × 160 pixels before training.

---

## Technologies Used

* Python
* TensorFlow
* Keras
* MobileNetV2
* YOLO
* OpenCV
* NumPy
* Pandas
* Streamlit

---

## Project Workflow

### 1. Data Preprocessing

* Load dataset from CSV file.
* Encode class labels.
* Resize images to 160 × 160 pixels.
* Normalize pixel values.

### 2. Model Training

* Use MobileNetV2 pre-trained on ImageNet.
* Freeze base model layers.
* Add custom classification layers.
* Train on waste classification dataset.

### 3. Model Evaluation

* Evaluate classification accuracy on validation data.
* Test predictions on sample waste images.

### 4. Waste Detection

* Use YOLO for object detection.
* Detect waste objects in video frames.

### 5. Waste Classification

* Extract detected objects.
* Pass detected regions to MobileNetV2 classifier.
* Predict waste category.

---

## Results

The model successfully:

* Detects waste objects using YOLO.
* Classifies waste into six categories.
* Supports real-time video-based waste monitoring.

---

## Future Improvements

* Increase dataset size.
* Deploy on cloud platforms.
* Add more waste categories.
* Integrate with IoT-based smart bins.
* Improve real-time detection speed.

---

## Applications

* Smart Cities
* Recycling Centers
* Waste Segregation Systems
* Environmental Monitoring
* Smart Dustbins

