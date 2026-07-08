import pandas as pd
from sklearn.preprocessing import LabelEncoder


def load_data(path):
    df = pd.read_csv(path)
    return df


def preprocess_data(df):

    df = df.copy()

    categorical_cols = [
        "learning_style",
        "career_goal",
        "skill_gap",
        "recommended_course"
    ]

    encoders = {}

    for col in categorical_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])

        encoders[col] = le

    return df, encoders


if __name__ == "__main__":

    df = load_data("data/raw_data.csv")

    processed_df, encoders = preprocess_data(df)

    processed_df.to_csv(
        "data/processed_data.csv",
        index=False
    )

    print("Data preprocessing completed.")
    print(processed_df.head())