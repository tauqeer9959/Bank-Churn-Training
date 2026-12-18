
# 🏦 Bank Customer Churn Prediction

An end-to-end Machine Learning project that predicts whether a bank customer is likely to leave the bank based on demographic, financial, and account-related information.

Developed as an Artificial Intelligence Final Lab Project at COMSATS University Islamabad, Abbottabad Campus.

## 🌐 Live Application

[Launch Bank Customer Churn Predictor](https://bankchurntraining.streamlit.app/)

## 👨‍💻 Project Members

| Name | Registration Number |
|---|---|
| Tauqeer Ahmad | SP25-BCS-063 |
| Nazeer Ullah | SP25-BCS-079 |
| Zakir Ullah | SP25-BCS-083 |
| Kamran Elahi | SP25-BCS-155 |

## 🎯 Project Objectives

- Understand the factors associated with customer churn.
- Perform exploratory data analysis and data preprocessing.
- Train and compare multiple machine learning models.
- Prevent data leakage using preprocessing pipelines.
- Optimize model performance through hyperparameter tuning.
- Deploy the selected model as an interactive web application.

## 📊 Dataset

The project uses the Bank Customer Churn Dataset.

- Total records: 10,000
- Original columns: 14
- Retained customers: 7,963 (79.63%)
- Churned customers: 2,037 (20.37%)
- Target variable: `Exited`
- Problem type: Binary Classification

### Dataset Source

[Kaggle — Bank Customer Churn Dataset](https://www.kaggle.com/datasets/shantanudhakadd/bank-customer-churn-dataset)

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Google Colab
- Streamlit
- GitHub
- Streamlit Community Cloud

## ⚙️ Machine Learning Workflow

1. Dataset loading and validation
2. Exploratory data analysis
3. Data cleaning
4. Feature engineering
5. Stratified 80/20 train-test split
6. Leakage-safe preprocessing pipelines
7. Baseline model training
8. Training multiple classification models
9. Five-fold cross-validation
10. Hyperparameter tuning using GridSearchCV
11. Model evaluation and comparison
12. Model serialization
13. Web application development
14. Public deployment and testing

## 🤖 Models Implemented

- Dummy Classifier (Baseline)
- Logistic Regression
- Random Forest Classifier
- Gradient Boosting Classifier
- Tuned Gradient Boosting Classifier

## 📈 Model Performance

Results obtained from the held-out test dataset containing 2,000 records:

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Dummy Classifier | 79.65% | 0.00% | 0.00% | 0.0000 | 0.5000 |
| Logistic Regression | 80.90% | 59.69% | 18.92% | 0.2873 | 0.7746 |
| Random Forest | 86.45% | 81.48% | 43.24% | 0.5650 | 0.8607 |
| Gradient Boosting | 86.95% | 78.74% | 49.14% | 0.6051 | 0.8701 |
| **Tuned Gradient Boosting** | **87.00%** | **78.38%** | **49.88%** | **0.6096** | **0.8689** |

All three candidate machine learning models outperform the dummy baseline in accuracy and positive-class F1-score.

## 🏆 Best Model

Gradient Boosting Classifier was selected based on the highest mean cross-validation F1-score.

| Parameter | Value |
|---|---|
| Learning Rate | 0.15 |
| Number of Estimators | 160 |
| Cross-Validation Folds | 5 |
| Hyperparameter Combinations | 9 |
| Mean CV F1-Score | 0.5843 |
| Test Accuracy | 87.00% |
| Test F1-Score | 0.6096 |

## 🖥️ Application Features

- Interactive customer information form
- Numerical and categorical input fields
- Automatic feature engineering
- Real-time churn prediction
- Estimated churn probability
- Input validation and error handling
- Integration with the saved machine learning pipeline

## 🧪 Live Application Testing

The deployed application was tested using three customer scenarios.

| Test Scenario | Prediction | Churn Probability |
|---|---|---:|
| Standard Customer | STAY | 1.89% |
| Older Customer | STAY | 10.01% |
| Extreme Input Customer | CHURN | 50.75% |

The live application results were also reproduced using the saved machine learning model.

## 📁 Project Structure

```
Bank-Churn-Training/
│
├── app.py
├── model.pkl
├── requirements.txt
├── SP25_BCS_063_080_FinalLab.ipynb
└── README.md
```

| File | Description |
|---|---|
| `app.py` | Streamlit web application |
| `model.pkl` | Trained model and preprocessing pipeline |
| `requirements.txt` | Required Python dependencies |
| `.ipynb` | Complete machine learning notebook |
| `README.md` | Project documentation |

## 🚀 Installation and Local Execution

Python 3.12 is recommended to reproduce the original training environment.

### 1. Clone the repository

```bash
git clone https://github.com/tauqe‌er9959/Bank-Churn-Training.git
cd Bank-Churn-Training
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows:

```powershell
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

Open the following address in your browser:

http://localhost:8501

## ☁️ Deployment

The application is deployed on Streamlit Community Cloud and integrated with this GitHub repository.

**Public URL:** https://bankchurntraining.streamlit.app/

## ⚠️ Project Limitations

- The dataset contains an imbalanced target distribution.
- The model identifies approximately 49.88% of actual churned customers at its default decision threshold.
- Training is based on a single historical dataset.
- Predictions for extreme or unseen customer profiles may be unreliable.
- Model fairness and probability calibration require further investigation.

## 🔮 Future Improvements

- Cost-sensitive learning and class imbalance handling
- Decision threshold optimization
- Explainable AI using SHAP
- Probability calibration
- Evaluation on independent banking datasets
- Customer retention recommendation system
- Model performance monitoring

## 🎓 Academic Information

- **University:** COMSATS University Islamabad
- **Campus:** Abbottabad
- **Degree:** BS Computer Science
- **Course:** Artificial Intelligence
- **Semester:** Fall 2026
- **Project Type:** Final Lab Project

## 📢 Disclaimer

This project was developed for academic and educational purposes. Its predictions should not be used as the sole basis for real-world banking or financial decisions.

---

Developed by BS Computer Science students at COMSATS University Islamabad, Abbottabad Campus.

