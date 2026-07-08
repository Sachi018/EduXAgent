import pandas as pd

df = pd.read_csv("data/raw_data.csv")

avg_score = (
    df["python_score"]
    + df["statistics_score"]
    + df["ml_score"]
    + df["dbms_score"]
) / 4


def categorize(score):

    if score >= 75:
        return "High"

    elif score >= 60:
        return "Medium"

    else:
        return "Low"


df["learning_level"] = avg_score.apply(categorize)

df.to_csv(
    "data/ml_dataset.csv",
    index=False
)

print(df["learning_level"].value_counts())
print("\nSaved Successfully")