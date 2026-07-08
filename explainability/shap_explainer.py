import pandas as pd
import joblib
import shap
import matplotlib.pyplot as plt

model = joblib.load(
    "models/learning_level_model.pkl"
)

df = pd.read_csv(
    "data/ml_dataset.csv"
)

features = [
    "cgpa",
    "python_score",
    "statistics_score",
    "ml_score",
    "dbms_score"
]

X = df[features]

explainer = shap.TreeExplainer(model)

shap_values = explainer.shap_values(X)

shap.summary_plot(
    shap_values,
    X,
    show=False
)

plt.savefig(
    "outputs/shap_summary.png",
    bbox_inches="tight"
)

print("SHAP Summary Saved")