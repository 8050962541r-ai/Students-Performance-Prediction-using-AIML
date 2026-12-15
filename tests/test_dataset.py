from pathlib import Path
import pandas as pd

def test_dataset_has_required_columns():
    path = Path(__file__).resolve().parents[1] / "data" / "students.csv"
    df = pd.read_csv(path)
    required = {"study_hours", "attendance", "previous_score", "assignment_score",
                "internal_score", "sleep_hours", "participation", "final_score"}
    assert required.issubset(df.columns)
    assert len(df) >= 20
