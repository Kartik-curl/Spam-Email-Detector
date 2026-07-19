# 📧 Spam Email Detector

# Live Link- https://spam-email-detector-by-kartik.streamlit.app

A machine learning-based **Spam Email Detector** built with **Streamlit** that classifies emails as **Spam** or **Ham (Not Spam)**. The application supports both manual text input and text file upload, making it easy to analyze individual emails or stored email content with a accuracy of 98%.

---

## 🚀 Features

- ✍️ Manual email text input
- 📄 Upload `.txt` email files for prediction
- 🤖 Spam/Ham prediction using a trained Machine Learning model
- 📊 Prediction confidence score
- 🧠 Train the model directly from the Streamlit interface
- 🗑️ Clear all inputs and results with a single click
- 📈 Display model performance metrics:
  - Accuracy
  - Precision
  - Recall
  - F1 Score

---

## 🖥️ User Interface

The application contains the following sections:

### 1. Text Input
Enter the email content manually for spam detection.

### 2. File Upload
Upload a `.txt` file containing email text for prediction.

### 3. Buttons

#### 🔍 Predict
Predicts whether the email is **Spam** or **Ham** and displays the confidence score.

#### 🗑️ Clear
Resets all inputs and prediction results.

#### 🧠 Train Model
Retrains the machine learning model using the available dataset and updates the saved model.

---

## 📊 Prediction Output

After clicking **Predict**, the application displays:

- Predicted Class (Spam / Ham)
- Confidence Score (%)
- Prediction Status

Example:

```
Prediction : Spam

Confidence : 98.74%
```

---

## 📈 Model Performance

The application also displays the evaluation metrics of the trained model:

| Metric | Description |
|---------|-------------|
| Accuracy | Overall prediction accuracy |
| Precision | Correctly predicted spam emails out of all predicted spam emails |
| Recall | Correctly detected spam emails out of all actual spam emails |
| F1 Score | Harmonic mean of Precision and Recall |

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Pickle

---

## 📂 Project Structure

```
Spam-Email-Detector/
│
├── dataset
        |── dataset.csv         # Spam email dataset
├── app.py                 # Streamlit application
├── model.pkl              # Trained ML model
├── model.py         # Model training script
├── README.md
├── requirements.txt
├── vectorizer.pkl         # Text vectorizer

```

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/Kartik-curl/Spam-Email-Detector.git
```

Move into the project directory:

```bash
cd Spam-Email-Detector
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

---

## 📋 Requirements

- Python 3.9+
- Streamlit
- Pandas
- NumPy
- Scikit-learn

---

## 🎯 Future Improvements

- Support PDF and DOCX email files
- Batch prediction for multiple emails
- Dark mode UI
- Model comparison (Naive Bayes, Logistic Regression, SVM)
- Email statistics dashboard
- Prediction history

---

## 👨‍💻 Author

**Kartik Thakur**

- AI & Machine Learning Enthusiast
- Python Developer
- Streamlit Developer

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share it with others!
