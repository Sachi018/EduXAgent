class CareerAgent:
    def get_required_skills(self, career_goal):
        career_map = {
            "Data Scientist": [
                "Python",
                "Statistics",
                "Machine Learning",
                "Data Visualization"
            ],
            "ML Engineer": [
                "Python",
                "Machine Learning",
                "Deep Learning",
                "MLOps"
            ],
            "AI Researcher": [
                "Python",
                "Research",
                "Deep Learning",
                "Statistics"
            ],
            "Data Analyst": [
                "Excel",
                "SQL",
                "Statistics",
                "Power BI"
            ],
            "Business Analyst": [
                "Excel",
                "SQL",
                "Power BI",
                "Communication"
            ],
            "Data Engineer": [
                "Python",
                "SQL",
                "Big Data",
                "ETL"
            ],
            "Software Developer": [
                "Programming",
                "DSA",
                "DBMS",
                "OOP"
            ],
            "Full Stack Developer": [
                "HTML/CSS",
                "JavaScript",
                "Backend",
                "Database"
            ],
            "Backend Developer": [
                "Python",
                "API Development",
                "Database",
                "System Design"
            ],
            "Frontend Developer": [
                "HTML",
                "CSS",
                "JavaScript",
                "React"
            ],
            "Cloud Engineer": [
                "Cloud Computing",
                "Linux",
                "Networking",
                "DevOps"
            ],
            "DevOps Engineer": [
                "Linux",
                "Docker",
                "CI/CD",
                "Cloud"
            ],
            "Cyber Security Analyst": [
                "Networking",
                "Linux",
                "Security",
                "Ethical Hacking"
            ],
            "Network Engineer": [
                "Networking",
                "Routing",
                "Switching",
                "Linux"
            ],
            "Blockchain Developer": [
                "Solidity",
                "Smart Contracts",
                "Cryptography",
                "Web3"
            ],
            "Mobile App Developer": [
                "Flutter",
                "Android",
                "iOS",
                "Firebase"
            ],
            "AI Product Manager": [
                "AI",
                "Product Strategy",
                "Analytics",
                "Communication"
            ],
            "UI/UX Designer": [
                "UI Design",
                "UX Research",
                "Figma",
                "Prototyping"
            ],
            "Software Tester": [
                "Manual Testing",
                "Automation Testing",
                "Selenium",
                "QA"
            ]
        }
        return career_map.get(career_goal, [])