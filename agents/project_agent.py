class ProjectAgent:

    def recommend_projects(
        self,
        career_goal,
        readiness_score
    ):

        projects = {

            "Data Scientist": {
                "beginner": [
                    "Student Performance Analysis",
                    "Sales Data Dashboard",
                    "Customer Data Analysis"
                ],
                "intermediate": [
                    "Customer Segmentation",
                    "Recommendation System",
                    "Churn Prediction"
                ],
                "advanced": [
                    "Predictive Analytics Platform",
                    "AI Business Intelligence Dashboard",
                    "Real-Time Data Analytics System"
                ]
            },

            "ML Engineer": {
                "beginner": [
                    "Iris Classification",
                    "Titanic Prediction",
                    "House Price Prediction"
                ],
                "intermediate": [
                    "Movie Recommendation System",
                    "Spam Detection",
                    "Sentiment Analysis"
                ],
                "advanced": [
                    "MLOps Pipeline",
                    "Real-Time Prediction System",
                    "AI Model Deployment Platform"
                ]
            },

            "AI Researcher": {
                "beginner": [
                    "Research Paper Summarizer",
                    "Image Classification",
                    "Text Classification"
                ],
                "intermediate": [
                    "Transformer Implementation",
                    "Research Reproduction Project",
                    "AI Benchmark Evaluation"
                ],
                "advanced": [
                    "Novel AI Research Project",
                    "LLM Fine-Tuning",
                    "Multi-Agent AI System"
                ]
            },

            "Data Analyst": {
                "beginner": [
                    "Excel Dashboard",
                    "Sales Analysis",
                    "Student Performance Dashboard"
                ],
                "intermediate": [
                    "Power BI Dashboard",
                    "Business Analytics Report",
                    "Market Analysis"
                ],
                "advanced": [
                    "Enterprise Analytics Platform",
                    "Executive KPI Dashboard",
                    "Forecasting System"
                ]
            },

            "Data Engineer": {
                "beginner": [
                    "ETL Pipeline",
                    "CSV Data Processing",
                    "Data Warehouse Setup"
                ],
                "intermediate": [
                    "Big Data Processing",
                    "Spark Pipeline",
                    "Cloud Data Pipeline"
                ],
                "advanced": [
                    "Real-Time Data Lake",
                    "Distributed Data Platform",
                    "Enterprise Data Engineering System"
                ]
            },

            "Software Developer": {
                "beginner": [
                    "Library Management System",
                    "Student Management System",
                    "Banking Application"
                ],
                "intermediate": [
                    "Inventory Management System",
                    "Hospital Management System",
                    "Online Examination System"
                ],
                "advanced": [
                    "ERP System",
                    "Enterprise Web Application",
                    "Microservices Platform"
                ]
            },

            "Full Stack Developer": {
                "beginner": [
                    "Portfolio Website",
                    "Blog Website",
                    "To-Do App"
                ],
                "intermediate": [
                    "E-Commerce Website",
                    "Social Media Platform",
                    "Job Portal"
                ],
                "advanced": [
                    "SaaS Application",
                    "Full Stack ERP",
                    "Real-Time Collaboration Platform"
                ]
            },

            "Backend Developer": {
                "beginner": [
                    "REST API",
                    "Authentication System",
                    "CRUD Application"
                ],
                "intermediate": [
                    "Payment Gateway Integration",
                    "Inventory API",
                    "Chat Backend"
                ],
                "advanced": [
                    "Scalable Microservices",
                    "Cloud-Native Backend",
                    "Distributed Backend System"
                ]
            },

            "Frontend Developer": {
                "beginner": [
                    "Portfolio Website",
                    "Landing Page",
                    "Responsive Website"
                ],
                "intermediate": [
                    "React Dashboard",
                    "Weather App",
                    "Task Management App"
                ],
                "advanced": [
                    "Enterprise UI System",
                    "Advanced React Platform",
                    "Real-Time Frontend Application"
                ]
            },

            "Mobile App Developer": {
                "beginner": [
                    "Calculator App",
                    "Notes App",
                    "To-Do App"
                ],
                "intermediate": [
                    "Weather App",
                    "Expense Tracker",
                    "Chat App"
                ],
                "advanced": [
                    "E-Commerce App",
                    "Food Delivery App",
                    "AI Mobile Assistant"
                ]
            },

            "Cloud Engineer": {
                "beginner": [
                    "AWS EC2 Deployment",
                    "Cloud Storage System",
                    "Virtual Network Setup"
                ],
                "intermediate": [
                    "Cloud Monitoring System",
                    "Serverless Application",
                    "Cloud Automation"
                ],
                "advanced": [
                    "Multi-Cloud Architecture",
                    "Cloud Security Platform",
                    "Enterprise Cloud Infrastructure"
                ]
            },

            "DevOps Engineer": {
                "beginner": [
                    "Linux Server Setup",
                    "Dockerized Application",
                    "CI/CD Pipeline"
                ],
                "intermediate": [
                    "Kubernetes Deployment",
                    "Monitoring Dashboard",
                    "Infrastructure Automation"
                ],
                "advanced": [
                    "Enterprise DevOps Platform",
                    "Cloud Native Infrastructure",
                    "GitOps System"
                ]
            },

            "Cyber Security Analyst": {
                "beginner": [
                    "Password Security Analyzer",
                    "Network Scanner",
                    "Security Audit Tool"
                ],
                "intermediate": [
                    "Vulnerability Scanner",
                    "Intrusion Detection System",
                    "Penetration Testing Lab"
                ],
                "advanced": [
                    "SOC Dashboard",
                    "Threat Intelligence Platform",
                    "Cyber Defense Framework"
                ]
            },

            "Network Engineer": {
                "beginner": [
                    "Network Topology Design",
                    "LAN Configuration",
                    "Packet Analyzer"
                ],
                "intermediate": [
                    "Enterprise Network Setup",
                    "VPN Implementation",
                    "Routing Simulation"
                ],
                "advanced": [
                    "Network Monitoring Platform",
                    "SDN Project",
                    "Enterprise Network Infrastructure"
                ]
            },

            "Blockchain Developer": {
                "beginner": [
                    "Simple Smart Contract",
                    "Crypto Wallet",
                    "Token Generator"
                ],
                "intermediate": [
                    "NFT Marketplace",
                    "Voting DApp",
                    "Crowdfunding Platform"
                ],
                "advanced": [
                    "Decentralized Exchange",
                    "DeFi Platform",
                    "Enterprise Blockchain Solution"
                ]
            },

            "UI/UX Designer": {
                "beginner": [
                    "Mobile App Wireframe",
                    "Website Redesign",
                    "Dashboard UI"
                ],
                "intermediate": [
                    "Figma Design System",
                    "UX Case Study",
                    "Interactive Prototype"
                ],
                "advanced": [
                    "Enterprise Design System",
                    "Complete Product UX Strategy",
                    "Cross-Platform Design Framework"
                ]
            },

            "Software Tester": {
                "beginner": [
                    "Manual Testing Project",
                    "Bug Tracking System",
                    "Test Case Repository"
                ],
                "intermediate": [
                    "Selenium Automation Framework",
                    "API Testing Suite",
                    "Performance Testing"
                ],
                "advanced": [
                    "Enterprise QA Platform",
                    "CI/CD Testing Integration",
                    "AI-Based Test Automation"
                ]
            },

            "AI Product Manager": {
                "beginner": [
                    "AI Product Roadmap",
                    "Market Research Analysis",
                    "User Requirement Study"
                ],
                "intermediate": [
                    "AI Product Strategy",
                    "Feature Prioritization System",
                    "Product Analytics Dashboard"
                ],
                "advanced": [
                    "Enterprise AI Product",
                    "AI Governance Framework",
                    "End-to-End Product Platform"
                ]
            }
        }

        if readiness_score < 60:
            level = "beginner"

        elif readiness_score < 80:
            level = "intermediate"

        else:
            level = "advanced"

        return projects.get(
            career_goal,
            {}
        ).get(
            level,
            ["Industry Project"]
        )