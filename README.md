# Emotion Detection using NLP

This project performs **Emotion Detection from text** using Natural Language Processing (NLP) and Machine Learning models.  
It predicts emotions such as **Joy, Sadness, Anger, Fear, Love** from user input text.

---


---

## 🧠 Techniques Used

### 🔹 Text Vectorization
- Bag of Words (BoW)
- TF-IDF (Term Frequency – Inverse Document Frequency)

### 🔹 Machine Learning Models
- Naive Bayes
- Logistic Regression

---

## ⚙️ Model Combinations and Accuracy

| Vectorizer | Model | Accuracy |
|------------|--------|-----------|
| Bag of Words | Naive Bayes | **0.768125** |
| Bag of Words | Logistic Regression | **0.8896875** |
| TF-IDF | Naive Bayes | **0.6609375** |
| TF-IDF | Logistic Regression | **0.8896875** |

---

## 📝 Dataset

- Dataset used: `train.txt`
- Each record contains a sentence and its corresponding emotion label.
- Example emotion labels:
  - joy
  - sadness
  - anger
  - fear
  - love

---

## 🚀 How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone https://github.com/DivyaLaxmi-div/NLP_Projects.git
