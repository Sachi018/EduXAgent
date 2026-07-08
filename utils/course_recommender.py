import pandas as pd


class CourseRecommender:

    def __init__(self):

        self.df = pd.read_csv(
            "data/raw_data.csv"
        )

    def get_courses(
        self,
        career_goal
    ):

        filtered = self.df[
            self.df["career_goal"] == career_goal
        ]

        courses = (
            filtered["recommended_course"]
            .dropna()
            .unique()
            .tolist()
        )

        return courses[:5]