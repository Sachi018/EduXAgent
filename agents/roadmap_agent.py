class RoadmapAgent:

    def generate_roadmap(self, career_goal):

        roadmaps = {

            "Data Scientist": [
                "Month 1: Python Fundamentals",
                "Month 2: Statistics & Probability",
                "Month 3: Machine Learning",
                "Month 4: Data Visualization",
                "Month 5: Real-world Data Science Project",
                "Month 6: Resume & Interview Preparation"
            ],

            "ML Engineer": [
                "Month 1: Python + NumPy",
                "Month 2: Statistics",
                "Month 3: Machine Learning",
                "Month 4: Deep Learning",
                "Month 5: MLOps",
                "Month 6: Industry Project + Resume"
            ],

            "AI Researcher": [
                "Month 1: Python & Mathematics",
                "Month 2: Statistics",
                "Month 3: Machine Learning",
                "Month 4: Deep Learning",
                "Month 5: Research Papers",
                "Month 6: Research Project"
            ],

            "Data Analyst": [
                "Month 1: Excel",
                "Month 2: SQL",
                "Month 3: Python",
                "Month 4: Power BI",
                "Month 5: Dashboard Project",
                "Month 6: Interview Preparation"
            ],

            "Business Analyst": [
                "Month 1: Excel Advanced",
                "Month 2: SQL",
                "Month 3: Power BI",
                "Month 4: Business Analytics",
                "Month 5: Case Studies",
                "Month 6: Industry Projects"
            ],

            "Software Developer": [
                "Month 1: Python Programming",
                "Month 2: Data Structures",
                "Month 3: Algorithms",
                "Month 4: DBMS",
                "Month 5: System Design",
                "Month 6: Full Stack Project"
            ],

            "Full Stack Developer": [
                "Month 1: HTML & CSS",
                "Month 2: JavaScript",
                "Month 3: React",
                "Month 4: Backend Development",
                "Month 5: Database Integration",
                "Month 6: Full Stack Project"
            ],

            "Backend Developer": [
                "Month 1: Python",
                "Month 2: APIs",
                "Month 3: Databases",
                "Month 4: Authentication & Security",
                "Month 5: System Design",
                "Month 6: Backend Project"
            ],

            "Frontend Developer": [
                "Month 1: HTML & CSS",
                "Month 2: JavaScript",
                "Month 3: React",
                "Month 4: Responsive Design",
                "Month 5: UI Optimization",
                "Month 6: Frontend Project"
            ],

            "Cloud Engineer": [
                "Month 1: Linux Basics",
                "Month 2: Networking",
                "Month 3: AWS Fundamentals",
                "Month 4: Azure/GCP",
                "Month 5: Cloud Security",
                "Month 6: Cloud Deployment Project"
            ],

            "DevOps Engineer": [
                "Month 1: Linux",
                "Month 2: Git & GitHub",
                "Month 3: Docker",
                "Month 4: Kubernetes",
                "Month 5: CI/CD Pipelines",
                "Month 6: DevOps Project"
            ],

            "Cyber Security Analyst": [
                "Month 1: Networking",
                "Month 2: Linux",
                "Month 3: Cyber Security Basics",
                "Month 4: Ethical Hacking",
                "Month 5: Penetration Testing",
                "Month 6: Security Audit Project"
            ],

            "Network Engineer": [
                "Month 1: Networking Fundamentals",
                "Month 2: Routing & Switching",
                "Month 3: Cisco CCNA",
                "Month 4: Network Security",
                "Month 5: Troubleshooting",
                "Month 6: Network Project"
            ],

            "Blockchain Developer": [
                "Month 1: Blockchain Basics",
                "Month 2: Solidity",
                "Month 3: Smart Contracts",
                "Month 4: Ethereum Development",
                "Month 5: DApps",
                "Month 6: Blockchain Project"
            ],

            "Mobile App Developer": [
                "Month 1: Programming Basics",
                "Month 2: Flutter / Android",
                "Month 3: UI Design",
                "Month 4: API Integration",
                "Month 5: Firebase",
                "Month 6: Mobile App Project"
            ],

            "AI Product Manager": [
                "Month 1: Product Management",
                "Month 2: AI Fundamentals",
                "Month 3: Market Research",
                "Month 4: Product Design",
                "Month 5: Agile Methodology",
                "Month 6: AI Product Case Study"
            ],

            "UI/UX Designer": [
                "Month 1: Design Principles",
                "Month 2: UX Research",
                "Month 3: Figma",
                "Month 4: Wireframing",
                "Month 5: Prototyping",
                "Month 6: Portfolio Project"
            ],

            "Software Tester": [
                "Month 1: Software Testing Basics",
                "Month 2: Manual Testing",
                "Month 3: Selenium",
                "Month 4: Automation Testing",
                "Month 5: API Testing",
                "Month 6: Testing Project"
            ]
        }

        return roadmaps.get(
            career_goal,
            [
                "Month 1: Learn Fundamentals",
                "Month 2: Build Core Skills",
                "Month 3: Intermediate Practice",
                "Month 4: Advanced Topics",
                "Month 5: Real-world Project",
                "Month 6: Resume & Interview Preparation"
            ]
        )