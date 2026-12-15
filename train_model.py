from src.model import train_model

if __name__ == "__main__":
    metrics, importances, features = train_model()
    print("Model training completed.")
    print(f"Test records: {metrics['test_rows']}")
    print(f"MAE:  {metrics['mae']:.2f}")
    print(f"RMSE: {metrics['rmse']:.2f}")
    print(f"R2:   {metrics['r2']:.3f}")
    print("\nFeature importance:")
    for name, value in sorted(zip(features, importances), key=lambda x: x[1], reverse=True):
        print(f"{name}: {value:.3f}")
    print("\nSaved model: models/student_performance_model.joblib")
