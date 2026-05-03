# 🧠 Digit Recognition AI

A real-time handwritten digit recognition application built using **TensorFlow/Keras** and a **Tkinter-based drawing interface**.
Users can draw digits on a canvas, and the model predicts the digit instantly.

---

## 📌 Overview

This project demonstrates a complete machine learning workflow:

* Training a neural network on the **MNIST dataset**
* Evaluating model performance
* Deploying the model in an **interactive GUI application**

Handwritten digit recognition is a classic computer vision problem where a model learns to classify images of digits (0–9).

---

## ✨ Features

* 🎨 Interactive drawing canvas (Tkinter)
* ⚡ Real-time prediction after drawing
* 🧠 Neural network trained on MNIST dataset
* 📊 Confidence score display
* 🖱️ Left-click draw / Right-click erase support

---

## 🧱 Project Structure

```
digit-recognition-ai/
├── main.py             # GUI application (draw + predict)
├── model_make.py       # Model training script
├── test.py             # Model evaluation script
├── handwritten.keras   # Trained model file
└── digits/             # (optional) test images
```

---

## ⚙️ Requirements

* Python 3.10 or 3.11
* pip

### Dependencies

```bash
pip install tensorflow numpy matplotlib opencv-python pillow
```

---

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/unicus1drive/digit-recognition-ai.git
cd digit-recognition-ai
```

---

### 2. (Optional) Train the model

```bash
python model_make.py
```

---

### 3. Run the application

```bash
python main.py
```

---

### 4. Use the app

* Draw a digit using **left mouse button**
* Erase using **right mouse button**
* Release mouse → model predicts
* Click **Clear** to reset canvas

---

### 5. Evaluate the model

```bash
python test.py
```

---

## 🧠 Model Details

* Dataset: **MNIST (28×28 grayscale images)**
* Architecture: Feedforward Neural Network
* Output: 10 classes (digits 0–9)

---

## ⚠️ Notes

* Accuracy may vary on user-drawn digits due to:

  * stroke thickness
  * alignment
  * noise

---

## 🙏 Credits

This project is based on and inspired by:

* 📺 YouTube Tutorial: https://www.youtube.com/watch?v=bte8Er0QhDg
* MNIST Dataset – handwritten digit dataset
* TensorFlow / Keras – machine learning framework
* OpenCV – image processing
* Tkinter – GUI framework

---

## 📈 Future Improvements

* Upgrade to CNN for higher accuracy
* Add data augmentation
* Improve preprocessing (centering, scaling)
* Export model for web/mobile use

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch
3. Make changes
4. Submit a pull request

---

## ⭐ Acknowledgement

If you find this project useful, consider starring the repository.

---
