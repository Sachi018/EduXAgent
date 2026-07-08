import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder


df = pd.read_csv("data/raw_data.csv")

features = [
    "cgpa",
    "python_score",
    "statistics_score",
    "ml_score",
    "dbms_score"
]

X = df[features]

target_encoder = LabelEncoder()

y = target_encoder.fit_transform(
    df["recommended_course"]
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

joblib.dump(
    model,
    "models/recommendation_model.pkl"
)

joblib.dump(
    target_encoder,
    "models/course_encoder.pkl"
)

print("\nModel Saved Successfully")