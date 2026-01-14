# END-TO-END-DATA-SCIENCE-PROJECT

**COMPANY**: CODTECH IT SOLUTIONS 

**NAME**: ANAM KAZI  

**INTERN ID**: CTIS0520  

**DOMAIN**: DATA SCIENCE  

**DURATION**: 4 WEEKS  

**INTERNSHIP PERIOD**: 18 DECEMBER 2025 - 15 JANUARY 2026  

**MENTOR**: NEELA SANTOSH KUMAR


# 🏠 House Price Prediction Web Application

## 📌 Project Description

The **House Price Prediction Project** is a web-based machine learning application designed to estimate the price of a house based on several key features such as **total area**, **number of bedrooms**, **number of bathrooms**, and **location**. The application leverages a **Linear Regression model** trained on historical housing data and deploys it using the **Flask web framework**, providing users with an intuitive interface for real-time predictions.

This project demonstrates the complete lifecycle of a machine learning system, starting from data preprocessing and model training to model serialization and deployment through a web application. It is ideal for beginners and intermediate learners who want to understand how machine learning models can be integrated into real-world applications.


## 🎯 Objectives

* To analyze historical housing data and identify relationships between property features and prices
* To train a machine learning model capable of predicting house prices
* To deploy the trained model using a lightweight web framework
* To provide users with a simple and interactive web interface for predictions
* To ensure consistency between training and deployment using serialized models


## 🛠️ Technologies and Tools Used

### Programming Language

* **Python** – The core programming language used for data processing, machine learning, and backend development.

### Development Environment

* **IDLE (Integrated Development and Learning Environment)**
  Used to write, test, and debug Python scripts such as `module.py` and `app.py`.

* **Text Editor**
  Used for developing the front-end interface (`index.html`) with HTML and basic CSS.

### Libraries and Frameworks

* **Flask**
  A micro web framework used to build the web application, manage routing, and handle HTTP requests.

* **Pandas**
  Used for data loading, cleaning, preprocessing, and feature engineering.

* **Scikit-learn**
  Provides the **Linear Regression** algorithm used to train the house price prediction model.

* **Pickle**
  Used to serialize (save) and deserialize (load) the trained machine learning model and feature columns.


## 📂 Project Structure

```
House-Price-Prediction/
│
├── app.py
├── module.py
├── data (1).csv
├── house_price_model.pkl
├── model_columns.pkl
│
├── templates/
│   └── index.html
│
└── README.md
```

### File Description

* **app.py**
  The main Flask application file. It initializes the Flask server, loads the trained model and column metadata, defines routes, and handles user requests for predictions.

* **module.py**
  Responsible for data preprocessing, feature engineering, and training the Linear Regression model using historical housing data.

* **data (1).csv**
  The dataset containing historical house sale records with various attributes and prices.I took this data from kaggle.com and filtered it.

* **house_price_model.pkl**
  The serialized trained Linear Regression model used for predictions.

* **model_columns.pkl**
  Stores the list of feature columns used during training to ensure consistency during prediction.

* **templates/index.html**
  The front-end interface that allows users to input house details and view predicted prices.


## 🔄 Functional Workflow

### 1. Data Preparation

The dataset is loaded using Pandas. Unnecessary or irrelevant columns are removed, and feature engineering is performed. For example, different area-related columns are combined into a single **total_area** feature to improve prediction accuracy.

### 2. Model Training

A **Linear Regression** model is trained using Scikit-learn. The model learns the relationship between house features and prices from historical data.

### 3. Model Serialization

After training, the model and feature column names are saved using Pickle. This ensures the same trained model can be reused without retraining.

### 4. Web Deployment

The serialized model is loaded into the Flask application (`app.py`). Flask handles user input, sends it to the model, and returns predictions.

### 5. User Interaction

Users access the application through a web browser, enter property details into a form, and submit the request.

### 6. Prediction Output

The backend processes the input, formats it correctly, and uses the trained model to generate and display the predicted house price.


## 🚀 Installation and Setup

### Prerequisites

* Python 3.x installed on your system
* Basic understanding of Python and Flask

### Step 1: Install Required Libraries

```bash
pip install flask pandas scikit-learn
```

### Step 2: Ensure Correct File Placement

* Place `app.py`, `house_price_model.pkl`, and `model_columns.pkl` in the root directory
* Place `index.html` inside a folder named `templates`

### Step 3: Run the Application

```bash
python app.py
```

### Step 4: Access the Application

Open your browser and navigate to:

```
http://127.0.0.1:5000/
```


## ✅ Features

* Real-time house price prediction
* Simple and clean user interface
* Lightweight and fast Flask backend
* Consistent model predictions using serialized files


## 🔮 Future Enhancements

* Use advanced models such as Random Forest or XGBoost
* Add more features like age of property, amenities, and proximity to facilities
* Improve UI with Bootstrap or React
* Deploy the application on cloud platforms like Heroku or AWS


## 📌 Conclusion

This House Price Prediction project effectively demonstrates how machine learning models can be trained and deployed as web applications. By combining Python, Scikit-learn, and Flask, the project bridges the gap between data science and real-world application development. It serves as a strong foundation for further enhancements and real-world deployment.

##Output

<img width="979" height="809" alt="Image" src="https://github.com/user-attachments/assets/17fe4b2b-0fc9-4243-abc0-388e71aae9f0" />



Just tell me 😊
