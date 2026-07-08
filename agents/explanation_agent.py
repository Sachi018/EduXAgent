class ExplanationAgent:

    def generate_explanation(
        self,
        student,
        learning_path
    ):

        explanation = []

        explanation.append(
            f"Career goal selected: {student['career_goal']}"
        )

        skills = student["skills"]

        for skill, score in skills.items():

            if score < 70:

                explanation.append(
                    f"{skill} score is low ({score})"
                )

            else:

                explanation.append(
                    f"{skill} score is strong ({score})"
                )

        if len(skills) > 0:
            avg_score = sum(skills.values()) / len(skills)
        else:
            avg_score = 0

        if avg_score >= 80:
            performance = "High"

        elif avg_score >= 60:
            performance = "Medium"

        else:
            performance = "Low"

        explanation.append(
            f"Performance level identified as {performance}"
        )

        recommended_courses = learning_path["recommended_courses"]

        explanation.append(
            f"{len(recommended_courses)} courses were recommended"
        )

        for course in recommended_courses:

            explanation.append(
                f"Recommended course: {course}"
            )

        return explanation