# 🍷 Wine Quality Prediction Using Machine Learning

## 📌 Project Overview

Wine Quality Prediction is a Machine Learning project that predicts the quality of wine based on its physicochemical properties.

This project uses a **K-Nearest Neighbors (KNN) Classification Algorithm** to predict wine quality based on 11 input features. A web application is developed using Python Flask, HTML, and CSS to allow users to enter wine characteristics and get predictions.

## 🎯 Project Objectives

- Predict wine quality using Machine Learning.
- Understand the KNN Classification algorithm.
- Build a user-friendly web application using Flask.
- Connect a trained ML model with a web interface.
- Display predicted wine quality based on user inputs.

## 🛠️ Technologies Used

- **Python** – Programming Language
- **Machine Learning** – KNN Classification
- **Flask** – Backend Web Framework
- **HTML** – Frontend Structure
- **CSS** – Frontend Styling
- **NumPy** – Numerical Operations
- **Scikit-learn** – Machine Learning Library
- **Pickle** – Model Serialization

## 📊 Input Features

The model uses the following 11 input features:

1. Fixed Acidity
2. Volatile Acidity
3. Citric Acid
4. Residual Sugar
5. Chlorides
6. Free Sulfur Dioxide
7. Total Sulfur Dioxide
8. Density
9. pH
10. Sulphates
11. Alcohol

## 🤖 Machine Learning Algorithm

**K-Nearest Neighbors (KNN)**

KNN is a supervised Machine Learning algorithm used for classification and regression problems.

In this project, KNN Classification is used to predict wine quality based on the given input features.

The trained model is saved as a Pickle file (`Wine_Quality_Prediction.pkl`) and loaded into the Flask application for making predictions.

## 📁 Project Structure

```text
Wine_Quality_Prediction/
│
├── app.py
├── Wine_Quality_Prediction.pkl
├── requirements.txt
├── README.md
│
└── templates/
    └── index.html
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/Wine-Quality-Prediction.git
```

### Step 2: Navigate to Project Folder

```bash
cd Wine-Quality-Prediction
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 6: Run the Flask Application

```bash
python app.py
```

### Step 7: Open in Browser

```text
http://127.0.0.1:5000/
```

## 🚀 How the Project Works

1. User opens the Wine Quality Prediction web application.
2. User enters the 11 wine characteristics.
3. The input data is submitted through the HTML form.
4. Flask receives the input values.
5. The trained KNN model processes the input.
6. The model predicts the wine quality.
7. The predicted result is displayed on the webpage.

## 📌 Application Features

- Simple and user-friendly interface.
- Machine Learning-based prediction.
- Flask backend integration.
- Real-time prediction after form submission.
- Responsive HTML and CSS design.

## 📦 Requirements

The project dependencies are listed in `requirements.txt`.

```text
Flask
numpy
scikit-learn==1.6.1
```

## 🔮 Future Enhancements

- Improve model accuracy through hyperparameter tuning.
- Compare multiple classification algorithms.
- Add graphical visualizations.
- Deploy the application online.
- Improve the user interface.

## 👨‍💻 Author

**Aravind Kumar**

B.Tech Computer Science and Engineering

Interested in Python, Machine Learning, Data Science, and Generative AI.

## ⭐ Acknowledgment

This project was developed as part of my Machine Learning learning journey to gain practical experience in model development and Flask-based web application deployment.

---

**If you find this project useful, don't forget to give it a ⭐ on GitHub!**