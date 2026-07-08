class CareerMatchAgent:

    def calculate_match(
        self,
        student,
        required_skills
    ):

        skills = student["skills"]

        scores = []

        for skill in required_skills:

            if skill in skills:
                scores.append(skills[skill])

        if len(scores) == 0:
            return 0

        return int(
            sum(scores) / len(scores)
        )