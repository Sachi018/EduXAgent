def predict_learning_level(student):

    skills = student.get("skills", {})

    # If no skills are available
    if not skills:
        return "Beginner"

    avg_skill = sum(skills.values()) / len(skills)

    if avg_skill >= 75:
        return "Advanced"

    elif avg_skill >= 50:
        return "Medium"

    else:
        return "Beginner"