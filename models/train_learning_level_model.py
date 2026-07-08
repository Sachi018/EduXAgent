import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder

# Load dataset
df = pd.read_csv("data/ml_dataset.csv")

# Features
X = df[
    [
        "cgpa",
        "python_score",
        "statistics_score",
        "ml_score",
        "dbms_score"
    ]
]

# Target
encoder = LabelEncoder()

y = encoder.fit_transform(
    df["learning_level"]
)

# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

# Prediction
predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

print("\nAccuracy:")
print(round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        predictions
    )
)

# Save model
joblib.dump(
    model,
    "models/learning_level_model.pkl"
)

joblib.dump(
    encoder,
    "models/learning_level_encoder.pkl"
)

print("\nModel Saved Successfully")