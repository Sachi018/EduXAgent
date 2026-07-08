class LearningPathAgent:

    def generate_learning_path(self, student):

        skills = student["skills"]

        recommended_courses = []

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

            "UI Design": "UI Design Fundamentals",

            "UX Research": "UX Research Essentials",

            "Figma": "Figma Masterclass",

            "Prototyping": "Interactive Prototyping",

            "Networking": "Computer Networking",

            "Routing & Switching": "CCNA Fundamentals",

            "Network Security": "Network Security Essentials",

            "Linux": "Linux Administration",

            "Docker": "Docker Fundamentals",

            "Kubernetes": "Kubernetes Administration",

            "CI/CD": "CI/CD Pipelines",

            "Cloud Computing": "Cloud Computing Fundamentals",

            "Ethical Hacking": "Ethical Hacking Basics",

            "Security": "Cyber Security Fundamentals",

            "Manual Testing": "Manual Testing",

            "Automation Testing": "Automation Testing using Selenium",

            "Selenium": "Selenium WebDriver",

            "Test Cases": "Software Testing & QA",

            "Blockchain": "Blockchain Fundamentals",

            "Solidity": "Solidity Development",

            "Smart Contracts": "Smart Contract Development",

            "Web3": "Web3 Development",

            "Cryptography": "Cryptography Basics",

            "Product Management": "Product Management Fundamentals",

            "AI Fundamentals": "AI Fundamentals",

            "Business Analysis": "Business Analysis Basics",

            "Communication": "Communication Skills",

            "APIs": "API Development",

            "Database": "Database Management",

            "System Design": "System Design Basics",

            "HTML/CSS": "HTML and CSS",

            "JavaScript": "JavaScript Programming",

            "Backend": "Backend Development",

            "DBMS": "Database Management Systems",

            "OOP": "Object Oriented Programming",

            "Programming": "Programming Fundamentals",

            "DSA": "Data Structures and Algorithms",

            "Big Data": "Big Data Fundamentals",

            "Cloud": "Cloud Fundamentals"
        }

        for skill, score in skills.items():

            if score < 70:

                if skill in course_mapping:

                    recommended_courses.append(
                        course_mapping[skill]
                    )

        if len(recommended_courses) == 0:

            recommended_courses.append(
                "Advanced Industry Project"
            )

        return {
            "recommended_courses": recommended_courses
        }