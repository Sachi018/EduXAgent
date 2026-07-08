class CareerRecommendationAgent:

    def recommend_career(self, student):

        interests = student["interests"]
        skills = student["skills"]

        avg_skill = (
            sum(skills.values()) / len(skills)
            if len(skills) > 0
            else 0
        )

        if (
            "Artificial Intelligence" in interests
            or "Machine Learning" in interests
        ):

            return {
                "career": "ML Engineer",
                "reason": [
                    "Interest in AI/ML",
                    "Suitable technical skill profile"
                ]
            }

        elif "Data Science" in interests:

            return {
                "career": "Data Scientist",
                "reason": [
                    "Interest in Data Science",
                    "Strong analytical potential"
                ]
            }

        elif "Web Development" in interests:

            return {
                "career": "Full Stack Developer",
                "reason": [
                    "Interest in Web Development",
                    "Good software development path"
                ]
            }

        elif "Cyber Security" in interests:

            return {
                "career": "Cyber Security Analyst",
                "reason": [
                    "Interest in Security",
                    "Strong cybersecurity pathway"
                ]
            }

        else:

            return {
                "career": "Software Developer",
                "reason": [
                    "Balanced profile",
                    "General software engineering fit"
                ]
            }