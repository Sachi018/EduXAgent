class ConfidenceAgent:

    def calculate_confidence(
        self,
        skill_score
    ):

        gap = 70 - skill_score

        if gap <= 0:
            return 100

        confidence = min(
            100,
            60 + gap
        )

        return confidence