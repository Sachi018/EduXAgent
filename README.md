\# EduXAgent



EduXAgent is an Explainable Agentic AI framework for transparent personalized learning path generation in higher education.



Unlike black-box recommendation systems, EduXAgent provides a white-box decision trace for every recommendation. It explains why a course is recommended, what skill gap was detected, how confidence was calculated, and how the learning path was generated.



\## Features



\- Student profile analysis

\- Skill gap detection

\- Career-based course recommendation

\- White-box explanation generation

\- Confidence score calculation

\- Personalized learning roadmap

\- Project recommendation

\- SHAP-based explainability

\- PDF/report-ready outputs

\- Streamlit dashboard



\## Agent Modules



\- Learner Profiling Agent

\- Skill Gap Agent

\- Career Agent

\- Career Match Agent

\- Course Recommendation Agent

\- Confidence Agent

\- Learning Path Agent

\- Roadmap Agent

\- Project Agent

\- Explanation Agent

\- White-Box Explanation Agent



\## Tech Stack



\- Python

\- Streamlit

\- Pandas

\- NumPy

\- Scikit-learn

\- Plotly

\- Matplotlib

\- SHAP

\- ReportLab

\- SQLite / CSV

\- GitHub

\- Streamlit Cloud



\## White-Box Decision Flow



Student Data  

→ Learner Profiling  

→ Skill Gap Detection  

→ Career Goal Matching  

→ Course Recommendation  

→ Confidence Calculation  

→ Explanation Generation  

→ Decision Trace  

→ Personalized Learning Path



\## How to Run Locally



```bash

pip install -r requirements.txt

streamlit run app.py

