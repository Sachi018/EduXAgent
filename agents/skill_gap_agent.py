class SkillGapAgent:

    def identify_skill_gap(self, student):

        skills = student["skills"]

        gaps = []

        for skill, score in skills.items():

            if score < 50:

                gaps.append(
                    f"{skill} (Critical)"
                )

            elif score < 70:

                gaps.append(
                    f"{skill} (Moderate)"
                )

        return gaps