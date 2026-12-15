# AI-Based Student Performance Prediction System

A complete beginner-friendly CSE mini-project using Python, Pandas, Scikit-learn, Random Forest Regression and Streamlit.

## Features
- Student academic and study data input
- Random Forest regression model
- Estimated final score (0–100)
- Illustrative High / Moderate / Needs support band
- Basic learning-support suggestions
- Training metrics (MAE, RMSE, R²)
- Project report and architecture/DFD diagrams

## Requirements
- Python 3.10+
- VS Code
- Windows, macOS or Linux

## Run in VS Code on Windows
1. Extract the ZIP and open `AI_Student_Performance_Prediction` in VS Code.
2. Open Terminal → New Terminal.
3. Create a virtual environment:
   ```powershell
   python -m venv venv
   ```
4. Activate:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, use Command Prompt:
   ```cmd
   venv\Scripts\activate.bat
   ```
5. Install dependencies:
   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```
6. Train:
   ```bash
   python train_model.py
   ```
7. Run:
   ```bash
   streamlit run app/streamlit_app.py
   ```
8. Open the local URL printed by Streamlit, usually http://localhost:8501.

## Project structure
```text
AI_Student_Performance_Prediction/
├── app/streamlit_app.py
├── data/students.csv
├── docs/project_report.md
├── docs/diagrams.md
├── models/                 # generated after training
├── src/model.py
├── train_model.py
├── tests/test_dataset.py
├── requirements.txt
└── README.md
```

## Dataset format
`data/students.csv` contains:
- `study_hours`: average daily study hours
- `attendance`: attendance percentage
- `previous_score`: previous exam score
- `assignment_score`: assignment score
- `internal_score`: internal assessment score
- `sleep_hours`: average sleep hours
- `participation`: class participation rating from 1 to 5
- `final_score`: target score to predict

The included dataset is synthetic demonstration data. Replace it with appropriately consented, representative and de-identified data for meaningful research. Keep column names consistent and use enough records for evaluation.

## Algorithm
1. Load and validate student dataset.
2. Separate input features and final-score target.
3. Split records into training and testing sets.
4. Train Random Forest Regressor.
5. Evaluate with MAE, RMSE and R².
6. Save model with Joblib.
7. Load model in Streamlit and predict a score for entered values.

## Academic and ethical limitations
This is a learning prototype, not a validated educational decision system. The sample data is synthetic and small; model scores do not establish real-world accuracy. Predictions can reflect data bias and should never be used alone for grading, admission, scholarships, discipline or other consequential decisions. Use human review, consent, privacy safeguards, and fairness evaluation.
