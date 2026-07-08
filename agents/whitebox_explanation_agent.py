class WhiteBoxExplanationAgent:

    def generate_whitebox_table(
        self,
        student,
        learning_path
    ):

        skills = student["skills"]

        course_mapping = {
            "Python": "Python Programming",
            "Machine Learning": "Machine Learning",
            "Deep Learning": "Deep Learning",
            "MLOps": "MLOps Fundamentals",
            "Statistics": "Statistics & Probability",
            "SQL": "SQL for Data Analysis",
            "Power BI": "Power BI Dashboarding",
            "Excel": "Advanced Excel",
            "Java/Kotlin": "Java & Kotlin Development",
            "Flutter": "Flutter Development",
            "Android": "Android App Development",
            "Firebase": "Firebase for Mobile Apps",
            "Blockchain": "Blockchain Fundamentals",
            "Solidity": "Solidity Development",
            "Smart Contracts": "Smart Contract Development",
            "Web3": "Web3 Development",
            "UI Design": "UI Design Fundamentals",
            "UX Research": "UX Research Essentials",
            "Figma": "Figma Masterclass",
            "Prototyping": "Interactive Prototyping"
        }

        whitebox_rows = []

        required_level = 70

        for skill, score in skills.items():

            if score < required_level:

                gap = required_level - score

                course = course_mapping.get(
                    skill,
                    "Skill Improvement Course"
                )

                confidence = min(
                    100,
                    60 + gap
                )

                whitebox_rows.append({
                    "Skill": skill,
                    "Score": score,
                    "Required Level": required_level,
                    "Gap": gap,
                    "Recommended Course": course,
                    "Confidence (%)": confidence,
                    "Explanation": (
                        f"{skill} score is {score}, below required level "
                        f"{required_level}. Gap is {gap}. Therefore, "
                        f"{course} is recommended."
                    )
                })

        return whitebox_rows