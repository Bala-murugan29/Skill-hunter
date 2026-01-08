"""
Initialize sample data for the Career Mentor system
- Sample job descriptions
- Course catalog
- Coding challenges
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent.rag_system import RAGSystem
from database.models import init_database
import config

# Sample Job Descriptions
SAMPLE_JOBS = [
    {
        "job_id": "job_001",
        "title": "Full Stack Developer",
        "company": "Tech Startup Inc",
        "description": "We are seeking a talented Full Stack Developer to join our growing team. You will work on building scalable web applications using modern technologies.",
        "requirements": [
            "Python", "JavaScript", "React", "Node.js", "SQL", "RESTful APIs",
            "Git", "Agile", "Problem-solving", "Communication"
        ],
        "metadata": {
            "experience_level": "mid",
            "job_type": "full_time",
            "location": "Remote"
        }
    },
    {
        "job_id": "job_002",
        "title": "Data Science Intern",
        "company": "Analytics Corp",
        "description": "Join our data science team as an intern. Work on real-world data analysis projects using Python and machine learning.",
        "requirements": [
            "Python", "Pandas", "NumPy", "Machine Learning", "SQL",
            "Data Visualization", "Statistics", "Jupyter Notebooks"
        ],
        "metadata": {
            "experience_level": "entry",
            "job_type": "internship",
            "location": "Hybrid"
        }
    },
    {
        "job_id": "job_003",
        "title": "Frontend Developer",
        "company": "Design Studios",
        "description": "Create beautiful, responsive web interfaces using modern frontend technologies. Collaborate with designers and backend developers.",
        "requirements": [
            "JavaScript", "React", "HTML", "CSS", "TypeScript",
            "Responsive Design", "Git", "RESTful APIs", "Figma"
        ],
        "metadata": {
            "experience_level": "junior",
            "job_type": "full_time",
            "location": "On-site"
        }
    },
    {
        "job_id": "job_004",
        "title": "Backend Engineer",
        "company": "Cloud Systems Ltd",
        "description": "Design and implement scalable backend services. Work with microservices architecture and cloud infrastructure.",
        "requirements": [
            "Python", "Java", "Docker", "Kubernetes", "AWS",
            "Microservices", "SQL", "NoSQL", "API Design", "System Design"
        ],
        "metadata": {
            "experience_level": "mid",
            "job_type": "full_time",
            "location": "Remote"
        }
    },
    {
        "job_id": "job_005",
        "title": "Machine Learning Engineer",
        "company": "AI Innovations",
        "description": "Build and deploy machine learning models at scale. Work on cutting-edge AI projects.",
        "requirements": [
            "Python", "TensorFlow", "PyTorch", "Machine Learning", "Deep Learning",
            "MLOps", "Docker", "AWS", "Data Engineering", "Model Deployment"
        ],
        "metadata": {
            "experience_level": "mid",
            "job_type": "full_time",
            "location": "Remote"
        }
    }
]

# Sample Courses
SAMPLE_COURSES = [
    {
        "course_id": "course_001",
        "title": "Complete Python Bootcamp",
        "provider": "Udemy",
        "description": "Learn Python programming from scratch. Covers basics to advanced concepts including OOP, data structures, and web development.",
        "skills": ["Python", "Programming Basics", "OOP", "Data Structures"],
        "duration_hours": 40,
        "level": "beginner",
        "url": "https://www.udemy.com/course/complete-python-bootcamp/"
    },
    {
        "course_id": "course_002",
        "title": "React - The Complete Guide",
        "provider": "Udemy",
        "description": "Master React including Hooks, Redux, React Router, and Next.js. Build modern web applications.",
        "skills": ["React", "JavaScript", "Frontend Development", "Redux"],
        "duration_hours": 48,
        "level": "intermediate",
        "url": "https://www.udemy.com/course/react-the-complete-guide/"
    },
    {
        "course_id": "course_003",
        "title": "Machine Learning Specialization",
        "provider": "Coursera",
        "description": "Learn machine learning fundamentals from Andrew Ng. Covers supervised and unsupervised learning.",
        "skills": ["Machine Learning", "Python", "Supervised Learning", "Unsupervised Learning"],
        "duration_hours": 60,
        "level": "intermediate",
        "url": "https://www.coursera.org/specializations/machine-learning-introduction"
    },
    {
        "course_id": "course_004",
        "title": "SQL for Data Analysis",
        "provider": "DataCamp",
        "description": "Master SQL for data analysis. Learn to write complex queries, joins, and aggregations.",
        "skills": ["SQL", "Data Analysis", "Database Management"],
        "duration_hours": 20,
        "level": "beginner",
        "url": "https://www.datacamp.com/courses/sql-for-data-analysis"
    },
    {
        "course_id": "course_005",
        "title": "AWS Certified Solutions Architect",
        "provider": "A Cloud Guru",
        "description": "Prepare for AWS certification. Learn cloud architecture, services, and best practices.",
        "skills": ["AWS", "Cloud Computing", "System Design", "DevOps"],
        "duration_hours": 50,
        "level": "intermediate",
        "url": "https://acloudguru.com/course/aws-certified-solutions-architect-associate"
    },
    {
        "course_id": "course_006",
        "title": "Docker and Kubernetes: The Complete Guide",
        "provider": "Udemy",
        "description": "Master containerization with Docker and orchestration with Kubernetes.",
        "skills": ["Docker", "Kubernetes", "DevOps", "Containers"],
        "duration_hours": 35,
        "level": "intermediate",
        "url": "https://www.udemy.com/course/docker-and-kubernetes-the-complete-guide/"
    },
    {
        "course_id": "course_007",
        "title": "Data Structures and Algorithms",
        "provider": "LeetCode",
        "description": "Master fundamental data structures and algorithms for technical interviews.",
        "skills": ["Data Structures", "Algorithms", "Problem Solving", "Python"],
        "duration_hours": 80,
        "level": "intermediate",
        "url": "https://leetcode.com/explore/"
    },
    {
        "course_id": "course_008",
        "title": "System Design Interview Prep",
        "provider": "Educative",
        "description": "Learn to design scalable systems. Covers databases, caching, load balancing, and more.",
        "skills": ["System Design", "Architecture", "Scalability", "Databases"],
        "duration_hours": 30,
        "level": "advanced",
        "url": "https://www.educative.io/courses/grokking-the-system-design-interview"
    }
]

# Sample Coding Challenges
SAMPLE_CHALLENGES = [
    {
        "challenge_id": "chal_001",
        "title": "Two Sum Problem",
        "description": "Given an array of integers and a target sum, find two numbers that add up to the target.",
        "difficulty": "easy",
        "skills": ["Python", "Arrays", "Hash Tables"],
        "topic": "Data Structures",
        "solution_notes": "Use a hash map to store seen numbers for O(n) solution"
    },
    {
        "challenge_id": "chal_002",
        "title": "Binary Tree Traversal",
        "description": "Implement inorder, preorder, and postorder traversal of a binary tree.",
        "difficulty": "medium",
        "skills": ["Python", "Trees", "Recursion"],
        "topic": "Data Structures",
        "solution_notes": "Can be solved recursively or iteratively using a stack"
    },
    {
        "challenge_id": "chal_003",
        "title": "API Rate Limiter",
        "description": "Design and implement a rate limiter for an API that allows N requests per minute.",
        "difficulty": "medium",
        "skills": ["System Design", "Python", "Algorithms"],
        "topic": "System Design",
        "solution_notes": "Consider sliding window or token bucket algorithms"
    },
    {
        "challenge_id": "chal_004",
        "title": "React Todo App",
        "description": "Build a todo list application with React. Include add, delete, and mark complete functionality.",
        "difficulty": "easy",
        "skills": ["React", "JavaScript", "Frontend Development"],
        "topic": "Web Development",
        "solution_notes": "Use React hooks (useState) for state management"
    },
    {
        "challenge_id": "chal_005",
        "title": "SQL Query Optimization",
        "description": "Given a slow SQL query, optimize it for better performance.",
        "difficulty": "medium",
        "skills": ["SQL", "Database Optimization", "Indexing"],
        "topic": "Databases",
        "solution_notes": "Consider indexes, query structure, and join optimization"
    },
    {
        "challenge_id": "chal_006",
        "title": "Implement LRU Cache",
        "description": "Design and implement a Least Recently Used (LRU) cache with O(1) operations.",
        "difficulty": "hard",
        "skills": ["Python", "Data Structures", "Hash Tables", "Linked Lists"],
        "topic": "Data Structures",
        "solution_notes": "Use combination of hash map and doubly linked list"
    },
    {
        "challenge_id": "chal_007",
        "title": "Deploy Flask App with Docker",
        "description": "Create a Dockerfile for a Flask application and deploy it.",
        "difficulty": "medium",
        "skills": ["Docker", "Flask", "Python", "DevOps"],
        "topic": "DevOps",
        "solution_notes": "Use multi-stage builds for optimization"
    },
    {
        "challenge_id": "chal_008",
        "title": "K-Means Clustering Implementation",
        "description": "Implement the K-means clustering algorithm from scratch.",
        "difficulty": "hard",
        "skills": ["Python", "Machine Learning", "NumPy", "Algorithms"],
        "topic": "Machine Learning",
        "solution_notes": "Initialize centroids, iterate until convergence"
    }
]


def populate_rag_system():
    """Populate the RAG system with sample data"""
    print("Initializing RAG system...")
    rag = RAGSystem()
    
    print(f"Adding {len(SAMPLE_JOBS)} job descriptions...")
    for job in SAMPLE_JOBS:
        rag.add_job_description(
            job_id=job["job_id"],
            title=job["title"],
            company=job["company"],
            description=job["description"],
            requirements=job["requirements"],
            metadata=job["metadata"]
        )
    
    print(f"Adding {len(SAMPLE_COURSES)} courses...")
    for course in SAMPLE_COURSES:
        rag.add_course(
            course_id=course["course_id"],
            title=course["title"],
            provider=course["provider"],
            description=course["description"],
            skills=course["skills"],
            duration_hours=course["duration_hours"],
            level=course["level"],
            url=course.get("url")
        )
    
    print(f"Adding {len(SAMPLE_CHALLENGES)} coding challenges...")
    for challenge in SAMPLE_CHALLENGES:
        rag.add_coding_challenge(
            challenge_id=challenge["challenge_id"],
            title=challenge["title"],
            description=challenge["description"],
            difficulty=challenge["difficulty"],
            skills=challenge["skills"],
            topic=challenge["topic"],
            solution_notes=challenge.get("solution_notes")
        )
    
    stats = rag.get_collection_stats()
    print(f"\nRAG system populated successfully!")
    print(f"Stats: {stats}")


def main():
    """Initialize database and populate sample data"""
    print("=" * 60)
    print("Career Mentor - Data Initialization")
    print("=" * 60)
    
    # Initialize database
    print("\nInitializing database...")
    init_database()
    print("Database initialized successfully!")
    
    # Populate RAG system
    print("\nPopulating RAG system with sample data...")
    populate_rag_system()
    
    print("\n" + "=" * 60)
    print("Initialization complete!")
    print("=" * 60)
    print("\nYou can now run the application:")
    print("  streamlit run app.py")


if __name__ == "__main__":
    main()
