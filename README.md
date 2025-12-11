

# 🌐 Multi-Language Text Detection using Neural Networks

*A Mini Project for NNDL (Neural Networks and Deep Learning)*

## 📌 Project Overview

This project implements a **Multi-Language Text Detection System** using Neural Networks and Deep Learning (TensorFlow + Keras).
The model classifies an input text into one of the supported languages based on trained linguistic patterns.

This project includes:

* Custom dataset generation (English, Hindi, Telugu, Tamil, Kannada)
* Preprocessing and tokenization
* LSTM-based deep learning model
* Deployment using Streamlit web UI
* End-to-end workflow: training → exporting model → real-time prediction

---

## 🚀 Features

### ✔ Multi-language classification

Supports **5 Indian & International languages**:

* English
* Hindi
* Telugu
* Tamil
* Kannada

### ✔ Deep Learning Model

Uses an **LSTM network** trained on text sequences.

### ✔ Real-time Prediction

Streamlit interface makes the model interactive and user-friendly.

### ✔ Custom Dataset

A 1000-sample dataset was generated exclusively for training this model.

### ✔ Modular Code Structure

* `/src/preprocess.py`
* `/src/model.py`
* `/src/train.py`
* `/src/predict.py`
* `app.py`

---

## 🧠 Tech Stack

| Layer           | Technologies Used       |
| --------------- | ----------------------- |
| Programming     | Python                  |
| ML/DL Framework | TensorFlow, Keras       |
| Preprocessing   | Scikit-learn, Tokenizer |
| Interface       | Streamlit               |
| Version Control | Git, GitHub             |

---

## 📁 Project Structure

```
language_detection/
│
├── data/
│   └── dataset.csv
│
├── src/
│   ├── preprocess.py
│   ├── model.py
│   ├── train.py
│   └── predict.py
│
├── app.py
├── requirements.txt
├── README.md
├── tokenizer.pkl
├── label_encoder.pkl
└── language_model.h5
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/bharathsai-123/NNDL-project.git
cd NNDL-project
```

### 2️⃣ Create a Virtual Environment (Optional but recommended)

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🏋️ Model Training

To train the language detection model:

```bash
python src/train.py
```

This will generate:

* `tokenizer.pkl`
* `label_encoder.pkl`
* `language_model.h5`

---

## ▶️ Run the Streamlit App

```bash
streamlit run app.py
```

Your app will open in the browser at:

```
http://localhost:8501
```

---

## 🧪 Example Prediction

Input:

```
हाय, आप कैसे हैं?
```

Output:

```
Detected Language: Hindi
```

---

## 📚 References

1. Aurelien Geron — *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow*
2. TensorFlow Documentation — [https://www.tensorflow.org](https://www.tensorflow.org)
3. François Chollet — *Deep Learning with Python*
4. Kaggle Language Detection Dataset — [https://www.kaggle.com/datasets/basilb2s/language-detection](https://www.kaggle.com/datasets/basilb2s/language-detection)
5. Jason Brownlee — Machine Learning Mastery

---

## 👨‍💻 Author

**Bharath Sai**
GitHub: [https://github.com/bharathsai-123](https://github.com/bharathsai-123)

---

## ⭐ Feedback

If you find this project helpful, please ⭐ star the repository!


