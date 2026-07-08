class CareerDiscoveryAgent:

    def suggest_career(self, student):

        skills = student["skills"]
        interests = student["interests"]

        recommendations = []

        python_score = skills.get("Python", 0)
        ml_score = skills.get("Machine Learning", 0)
        dl_score = skills.get("Deep Learning", 0)

        if (
            python_score >= 70 and
            ml_score >= 70 and
            dl_score >= 70
        ):
            recommendations.append(
                ("ML Engineer", 92)
            )

        if (
            python_score >= 70 and
            ml_score >= 60
        ):
            recommendations.append(
                ("Data Scientist", 88)
            )

        if "Research" in interests:
            recommendations.append(
                ("AI Researcher", 81)
            )

        if not recommendations:
            recommendations.append(
                ("Data Analyst", 70)
            )

        return recommendations