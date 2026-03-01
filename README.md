🌾 Intelligent Crop Recommendation System
📌 Overview

The Intelligent Crop Recommendation System is a Machine Learning–based decision support application that recommends the most suitable crop based on soil nutrients and environmental parameters.

The system analyzes soil properties such as Nitrogen (N), Phosphorus (P), Potassium (K), pH, temperature, humidity, and rainfall to predict the optimal crop using supervised learning algorithms.

This project demonstrates the practical application of machine learning in agriculture to support data-driven farming decisions.

🎯 Problem Statement

Selecting the appropriate crop based on soil and climate conditions is essential for improving agricultural yield and sustainability.

This system helps farmers and agricultural planners make informed crop selection decisions using predictive analytics.

🧠 Machine Learning Models Used

Decision Tree

Random Forest

Support Vector Machine (SVM)

The system automatically selects the best-performing model based on accuracy.

📊 Input Features

Nitrogen (N)

Phosphorus (P)

Potassium (K)

Temperature

Humidity

pH

Rainfall

🚀 Key Features

✅ Multi-model comparison

✅ Automatic best model selection

✅ Confidence score display

✅ Feature importance visualization

✅ Fertilizer suggestion logic

✅ Interactive Streamlit dashboard

✅ Downloadable PDF prediction report

✅ Clean modular project structure

🏗 Project Architecture

Data → Preprocessing → Model Training → Evaluation → Streamlit UI → PDF Report Generation

📂 Project Structure
Crop-Recommendation-ML
│
├── app/                # Streamlit application
├── data/               # Dataset folder
├── model/              # Trained models
├── src/                # Model training scripts
├── venv/               # Virtual environment (ignored in Git)
├── README.md
├── requirements.txt
└── .gitignore
⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone <your-repository-link>
cd Crop-Recommendation-ML
2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Add Dataset

Place the full dataset file inside:

data/crop_data.csv
▶️ How to Run
Train the Model
cd src
python train_model.py
Run the Application
cd ../app
streamlit run app.py
📈 Model Evaluation

Accuracy-based model selection

Feature importance analysis

Confidence score for predictions

🔮 Future Enhancements

Integration with IoT soil sensors

Real-time weather API integration

Mobile application support

Deployment on cloud platforms

Multi-language support for farmers

👨‍💻 Author

Vishaal
B.E. Computer Science & Engineering