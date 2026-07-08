class LearnerAgent:

    def analyze_student(self, student):

        # Safely grab the skills dictionary to prevent crashes if it's empty or missing
        skills = student.get("skills", {})

        strengths = []
        weaknesses = []

        for skill, score in skills.items():

            if score >= 75:
                strengths.append(skill)

            elif score < 70:
                weaknesses.append(skill)

        if len(skills) > 0:
            avg_score = sum(skills.values()) / len(skills)
        else:
            avg_score = 0

        if avg_score >= 80:
            performance_level = "High"

        elif avg_score >= 60:
            performance_level = "Medium"

        else:
            performance_level = "Low"

        return {
            "performance_level": performance_level,
            "strengths": strengths,
            "weaknesses": weaknesses
        }