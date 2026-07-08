def local_mentor(question):

    question = question.lower()

    if "data analyst" in question:

        return """
Roadmap to become a Data Analyst:

1. Learn Excel
2. Learn SQL
3. Learn Python
4. Learn Statistics
5. Learn Power BI
6. Build Projects
7. Apply for Internships
"""

    elif "ml engineer" in question:

        return """
Roadmap to become an ML Engineer:

1. Python
2. Statistics
3. Machine Learning
4. Deep Learning
5. MLOps
6. Deploy Projects
7. Build Portfolio
"""

    else:

        return """
Focus on:
• Programming
• Mathematics
• Projects
• Communication Skills
• Internships
"""