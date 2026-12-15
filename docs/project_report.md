# PROJECT REPORT
## AI-BASED STUDENT PERFORMANCE PREDICTION SYSTEM

### Abstract
This project demonstrates a machine-learning application that estimates a student's final academic score from selected study and academic indicators. The system uses Python, Pandas and Scikit-learn. A Random Forest Regression model learns patterns from a structured dataset containing study hours, attendance, previous scores, assignment scores, internal assessment scores, sleep hours and class participation. A Streamlit interface collects the input values and displays an estimated score with general learning-support suggestions. The supplied dataset is synthetic and intended only for demonstrating the software workflow; it is not a validated dataset of actual student outcomes.

### 1. Introduction
Academic performance can be influenced by multiple factors, including attendance, preparation, assessment performance and study habits. Machine learning can be used to explore relationships among these variables and create a prototype that estimates a continuous score. This project demonstrates the data preparation, model training, evaluation and user-interface stages.

### 2. Problem Statement
To develop a simple web-based application that uses selected academic and study-related inputs to estimate a student's final examination score using a supervised machine-learning regression algorithm.

### 3. Objectives
- Collect and organize student-related academic data.
- Prepare numerical features for machine learning.
- Train a Random Forest regression model.
- Estimate a final score from user-entered values.
- Evaluate the model using MAE, RMSE and R².
- Provide general, non-punitive learning-support suggestions.

### 4. Scope
The prototype predicts a numerical score using the features in the sample dataset. It is intended for academic demonstration and experimentation. It does not diagnose learning difficulties or make decisions about a student's future.

### 5. Existing System
Academic performance is commonly reviewed using examination marks, attendance and teacher observations. Manual analysis across multiple records may be time-consuming and may not easily reveal patterns among several variables.

### 6. Proposed System
The proposed system accepts study and academic indicators through a web interface. A trained Random Forest Regressor processes the inputs and estimates a final score. The interface displays the estimate and optional suggestions based on selected input thresholds.

### 7. Technologies Used
- Python: implementation language.
- Pandas and NumPy: data handling.
- Scikit-learn: model training and evaluation.
- Random Forest Regressor: supervised learning algorithm.
- Joblib: model persistence.
- Streamlit: interactive web application.
- VS Code: development environment.

### 8. System Requirements
**Hardware:** Dual-core processor or better, 4 GB RAM minimum (8 GB recommended), and sufficient storage.

**Software:** Windows/macOS/Linux, Python 3.10 or later, VS Code and a modern browser.

### 9. System Modules
1. Data collection: reads student records from CSV.
2. Data validation: checks required columns and missing values.
3. Model training: splits data and fits Random Forest Regression.
4. Model evaluation: calculates MAE, RMSE and R² on held-out records.
5. Prediction: estimates score for a new input record.
6. User interface: collects inputs and displays output.
7. Suggestion module: provides basic study-support prompts using transparent thresholds.

### 10. Methodology
The CSV dataset is loaded and checked for required fields. Rows with missing required values are removed. Seven input features are separated from the final-score target. The dataset is split into training and testing subsets. A Random Forest Regressor is trained on the training data. Its performance is evaluated on the test data using Mean Absolute Error, Root Mean Squared Error and R². The fitted model is saved using Joblib and loaded by the Streamlit application.

### 11. Algorithm
1. Start.
2. Load student dataset.
3. Validate required columns and records.
4. Select input features and target score.
5. Split data into training and testing sets.
6. Train Random Forest Regressor.
7. Predict test-set scores.
8. Calculate MAE, RMSE and R².
9. Save trained model.
10. Accept new student input through the interface.
11. Predict estimated final score.
12. Display result and learning-support suggestions.
13. Stop.

### 12. Testing
- Test 1: Start app before training; it should display model-training instructions.
- Test 2: Train with valid CSV; model file should be generated.
- Test 3: Enter valid feature values; estimated score should be displayed.
- Test 4: Enter low attendance; the app should show a supportive attendance suggestion.
- Test 5: Remove a required CSV column; training should show a clear validation error.

### 13. Advantages
- Easy-to-use interface.
- Demonstrates end-to-end supervised learning.
- Produces a continuous score estimate.
- Training metrics are printed for evaluation.
- Can be extended with larger, validated datasets.

### 14. Limitations
- Included dataset is synthetic and small.
- Model predictions may not generalize to real students.
- Important factors may be missing or measured inaccurately.
- A predicted score is uncertain and must not be treated as a guaranteed result.
- The model may reproduce bias present in training data.

### 15. Future Enhancements
- Use larger, consented and de-identified institutional datasets.
- Compare Linear Regression, Decision Trees, Random Forest and Gradient Boosting.
- Add cross-validation and fairness analysis.
- Include explainability for predictions.
- Track progress over time with student consent.
- Add teacher/admin dashboards with role-based access and privacy controls.

### 16. Conclusion
The project presents an educational prototype for estimating academic scores using Random Forest Regression. It demonstrates data preparation, supervised model training, evaluation and web-based deployment. The prototype is useful for learning AI/ML concepts, but the synthetic dataset and unvalidated model make it unsuitable for real academic decisions without further research and safeguards.

### References
1. Scikit-learn documentation: https://scikit-learn.org/
2. Streamlit documentation: https://docs.streamlit.io/
3. Pandas documentation: https://pandas.pydata.org/docs/
4. Breiman, L. (2001). Random Forests. *Machine Learning*, 45, 5–32.
