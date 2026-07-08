import os

try:
    from google import genai
except:
    genai = None


def fallback_response(question):

    q = question.lower()

    if "data scientist" in q:

        return """
📊 Data Scientist Roadmap (3 Months)

Month 1
• Python Fundamentals
• NumPy
• Pandas
• Statistics
• Probability

Month 2
• Data Visualization
• Machine Learning Basics
• Regression
• Classification
• Scikit-Learn

Month 3
• SQL
• End-to-End Project
• Kaggle Practice
• Resume Building
• Interview Preparation
"""

    elif "ml engineer" in q:

        return """
🤖 ML Engineer Roadmap (3 Months)

Month 1
• Python
• Statistics
• Linear Algebra
• Machine Learning Fundamentals

Month 2
• Deep Learning
• TensorFlow
• Computer Vision
• NLP Basics

Month 3
• MLOps
• Docker
• Deployment
• Portfolio Project
• Interview Preparation
"""

    elif "data analyst" in q:

        return """
📈 Data Analyst Roadmap (3 Months)

Month 1
• Excel
• SQL
• Statistics

Month 2
• Python
• Pandas
• Data Visualization

Month 3
• Power BI
• Dashboard Projects
• Resume
• Interview Preparation
"""

    else:

        return """
🎓 Career Learning Roadmap

1. Learn Fundamentals
2. Practice Projects
3. Build Portfolio
4. Prepare Resume
5. Apply for Internships
6. Prepare for Interviews
"""


def ask_ai_mentor(question):

    try:

        api_key = os.getenv("GEMINI_API_KEY")

        if api_key and genai:

            client = genai.Client(api_key=api_key)

            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=question
            )

            return response.text

        else:
            return fallback_response(question)

    except Exception:
        return fallback_response(question)