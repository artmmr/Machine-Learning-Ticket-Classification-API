from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline


DATA_OUTPUT_PATH = Path("data/ml_tickets.csv")
MODEL_OUTPUT_PATH = Path("app/ml/models/category_model.pkl")


def create_training_data() -> pd.DataFrame:
    """Create a synthetic ticket dataset for text classification."""

    tickets = [
        # IT
        ("Login problem", "User cannot log into the internal dashboard", "IT", "medium"),
        ("Password reset failed", "Employee cannot reset password using the portal", "IT", "medium"),
        ("Database connection failed", "Application cannot connect to production database", "IT", "high"),
        ("Computer running slowly", "Employee laptop is very slow after update", "IT", "low"),
        ("VPN not working", "User cannot connect to company VPN from home", "IT", "high"),
        ("Email delivery issue", "Outgoing emails are stuck and not delivered", "IT", "medium"),
        ("Software installation failed", "Required software package cannot be installed on workstation", "IT", "medium"),
        ("Server error", "Internal server returns error 500 during login", "IT", "high"),

        # Engineering
        ("Pressure sensor issue", "Pressure sensor gives unstable readings during operation", "Engineering", "high"),
        ("Pump vibration", "Pump shows abnormal vibration during night shift", "Engineering", "high"),
        ("Temperature alarm", "Reactor temperature exceeded normal threshold", "Engineering", "high"),
        ("Valve calibration needed", "Control valve requires calibration after maintenance", "Engineering", "medium"),
        ("Flow meter inaccurate", "Flow meter reports inconsistent flow values", "Engineering", "high"),
        ("Pipeline inspection", "Pipeline section requires technical inspection", "Engineering", "medium"),
        ("Motor overheating", "Electric motor temperature is above acceptable limit", "Engineering", "high"),
        ("Sensor replacement", "Level sensor needs replacement due to incorrect readings", "Engineering", "medium"),

        # Finance
        ("Invoice mismatch", "Invoice amount does not match purchase order", "Finance", "medium"),
        ("Payment delay", "Supplier payment has not been processed on time", "Finance", "high"),
        ("Budget report error", "Monthly budget report contains incorrect totals", "Finance", "medium"),
        ("Tax document missing", "Required tax document is missing from financial records", "Finance", "high"),
        ("Expense approval issue", "Employee expense approval is blocked in the system", "Finance", "medium"),
        ("Purchase order correction", "Purchase order must be corrected before invoice approval", "Finance", "medium"),
        ("Wrong cost center", "Cost was assigned to the wrong cost center", "Finance", "low"),
        ("Accounting export failed", "Accounting data export failed during month-end closing", "Finance", "high"),

        # HR
        ("Vacation request issue", "Employee cannot submit vacation request in HR system", "HR", "low"),
        ("Salary document missing", "Employee cannot find salary document in portal", "HR", "medium"),
        ("Onboarding access", "New employee needs access to onboarding documents", "HR", "medium"),
        ("Contract update", "Employment contract needs to be updated", "HR", "medium"),
        ("Training registration", "Employee cannot register for internal training", "HR", "low"),
        ("Sick leave document", "Sick leave document needs HR review", "HR", "medium"),
        ("Employee record correction", "Employee personal data needs correction in HR system", "HR", "medium"),
        ("Recruitment approval", "New job opening requires HR approval", "HR", "high"),

        # Maintenance
        ("Maintenance required", "Machine requires scheduled maintenance check", "Maintenance", "medium"),
        ("Filter replacement", "Air filter needs replacement in production area", "Maintenance", "medium"),
        ("Broken light", "Light fixture is broken in office corridor", "Maintenance", "low"),
        ("Cooling system check", "Cooling system requires inspection after alarm", "Maintenance", "high"),
        ("Door repair", "Security door does not close properly", "Maintenance", "medium"),
        ("Machine lubrication", "Machine parts require lubrication according to schedule", "Maintenance", "low"),
        ("Safety inspection", "Workplace safety inspection needs to be performed", "Maintenance", "high"),
        ("Heating problem", "Heating system is not working in meeting room", "Maintenance", "medium"),
    ]

    df = pd.DataFrame(
        tickets,
        columns=['title', 'description', 'category', 'priority']
    )

    df['text'] = (
        df['title'].str.lower().str.strip()
        + ' '
        + df['description'].str.lower().str.strip()
    )

    return df


def train_model(df: pd.DataFrame) -> Pipeline:
    """Train a text classifier model on the synthetic dataset."""

    X = df["text"]
    y = df["category"]

    # The dataset is intentionally small and synthetic, so the holdout split is
    # illustrative rather than a reliable production-quality validation.
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y,
    )

    model = Pipeline(
        steps=[
            ("tfidf", TfidfVectorizer()),
            ("classifier", LogisticRegression(max_iter=1000, random_state=42)),
        ]
    )

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    print("Illustrative evaluation metrics:")
    print(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}")
    print("Classification report:")
    print(classification_report(y_test, y_pred))
    print("Confusion matrix:")
    print(confusion_matrix(y_test, y_pred))

    return model


def test_model(model: Pipeline) -> None:
    """Test the model with new examples."""

    examples = [
        "User cannot access the VPN connection",
        "Pressure sensor reports incorrect values",
        "Invoice has wrong amount",
        "Employee cannot submit vacation request",
        "Cooling system requires inspection",
    ]

    predictions = model.predict(examples)

    print("\nManual test predictions:")
    for text, prediction in zip(examples, predictions):
        print(f"{text} → {prediction}")


def save_model(model: Pipeline, path: Path) -> None:
    """Save trained model to disk."""
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)
    print(f"\nModel saved to: {path}")


def main() -> None:
    df = create_training_data()

    DATA_OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(DATA_OUTPUT_PATH, index=False)
    print(f"Training dataset saved to: {DATA_OUTPUT_PATH}")

    model = train_model(df)

    test_model(model)

    save_model(model, MODEL_OUTPUT_PATH)


if __name__ == "__main__":
    main()
