# SYSTEM DIAGRAMS

## System architecture
```mermaid
flowchart TD
 U[Student / Faculty User] --> UI[Streamlit Interface]
 UI --> IN[Academic and Study Inputs]
 IN --> VAL[Input Validation]
 VAL --> ML[Trained Random Forest Regressor]
 DATA[(Student Dataset)] --> TRAIN[Training and Evaluation]
 TRAIN --> MODEL[(Saved Model)]
 MODEL --> ML
 ML --> PRED[Estimated Final Score]
 PRED --> OUT[Result and Learning Suggestions]
 OUT --> UI
```

## Level 0 DFD
```mermaid
flowchart LR
 U[User] -->|Student input values| S((Performance Prediction System))
 S -->|Estimated score and suggestions| U
 D[(Trained ML model)] --> S
```

## Level 1 DFD
```mermaid
flowchart TD
 U[User] --> P1[1. Enter student details]
 P1 --> P2[2. Validate input]
 P2 --> P3[3. Prepare feature record]
 M[(Saved Random Forest model)] --> P4[4. Predict score]
 P3 --> P4
 P4 --> P5[5. Display estimate and suggestions]
 P5 --> U
```

## Use case diagram
```mermaid
flowchart LR
 Student((Student / Faculty)) --> A[Enter academic details]
 Student --> B[Request prediction]
 Student --> C[View estimated score]
 Developer((Developer)) --> D[Prepare dataset]
 Developer --> E[Train and evaluate model]
 E --> F[(Saved model)]
 F --> B
```

## Activity diagram
```mermaid
flowchart TD
 A([Start]) --> B[Open application]
 B --> C[Enter student information]
 C --> D{Inputs valid?}
 D -- No --> C
 D -- Yes --> E[Load trained model]
 E --> F[Estimate final score]
 F --> G[Display result]
 G --> H([End])
```
