# 🌾 Crop Yield Prediction Using Machine Learning

## 📌 Project Overview

Crop Yield Prediction is a Machine Learning project that predicts agricultural crop yield using historical agricultural data and environmental factors.

The project focuses on India-specific agricultural data to analyze the relationship between crop production and factors such as average temperature, rainfall, pesticides, and other agricultural parameters.

The main objective is to support data-driven agricultural decisions through Machine Learning predictions.

## 🎯 Objectives

- Analyze agricultural data related to crop production in India.
- Perform data cleaning and preprocessing.
- Identify important factors influencing crop yield.
- Build a Machine Learning model for crop yield prediction.
- Develop an interactive web application using Streamlit.
- Generate predictions based on user-provided inputs.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- VS Code

## 📂 Project Structure

```text
Crop-Yield-Prediction/
│
├── app.py
├── crop_yield.py
├── crop_yield_model.pkl
├── crop_yield_dataset.csv.xlsx
├── requirements.txt
├── README.md
└── .gitignore
```

## 🔄 Project Workflow

1. **Data Collection:** Load the agricultural crop yield dataset.
2. **Data Cleaning:** Handle missing values, duplicate records, and inconsistent data.
3. **Data Filtering:** Filter the dataset to include India-specific records.
4. **Exploratory Data Analysis:** Analyze agricultural trends and relationships using visualizations.
5. **Feature Engineering:** Encode categorical variables and prepare input features.
6. **Model Training:** Train a Linear Regression model using Scikit-learn.
7. **Model Evaluation:** Evaluate model performance using R² score and error metrics.
8. **Model Saving:** Save the trained model using Joblib.
9. **Deployment:** Build and deploy an interactive application using Streamlit.

## 🤖 Machine Learning Model

**Algorithm:** Linear Regression

The model learns relationships between agricultural input features and crop yield values to generate predictions.

Model evaluation metrics include:

- R² Score
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)

## 🚀 Installation and Execution

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project folder

```bash
cd Crop-Yield-Prediction
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Expected Output

- India-specific agricultural data analysis.
- Crop yield predictions based on input features.
- Interactive prediction interface.
- Machine Learning model evaluation results.

## 🌐 Live Application

Add  deployed Streamlit application URL here: [http://localhost:8501/](url)

STREAMLIT_APP_URL : [http://localhost:8501/](url)

## 👩‍💻 Author

**Kavya Obillineni**

GitHub: https://github.com/KavyaObillineni

LinkedIn: https://www.linkedin.com/in/kavya-obillineni/

---

⭐ If you find this project useful, consider giving it a star!
