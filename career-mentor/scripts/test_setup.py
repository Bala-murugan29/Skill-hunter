"""
Quick test script to verify the Career Mentor system setup
"""
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

print("=" * 70)
print("Career Readiness Mentor - System Test")
print("=" * 70)

# Test 1: Configuration
print("\n[1/6] Testing Configuration...")
try:
    import config
    print(f"✓ Config loaded")
    print(f"  - Model: {config.MODEL_NAME}")
    print(f"  - Database: {config.DATABASE_URL}")
    
    if not config.OPENROUTER_API_KEY:
        print("  ⚠ WARNING: OpenRouter API Key not set!")
        print("  Please set OPENROUTER_API_KEY in your .env file")
    else:
        print("  OpenRouter API Key: OK")
        print(f"  - API Key: {'*' * 20}{config.OPENROUTER_API_KEY[-4:]}")
except Exception as e:
    print(f"✗ Configuration error: {e}")
    sys.exit(1)

# Test 2: Database
print("\n[2/6] Testing Database...")
try:
    from database import init_database, get_session, Student
    
    # Initialize database
    init_database()
    print("✓ Database initialized")
    
    # Test session
    session = get_session()
    student_count = session.query(Student).count()
    print(f"  - Students in database: {student_count}")
    session.close()
    
except Exception as e:
    print(f"✗ Database error: {e}")
    sys.exit(1)

# Test 3: RAG System
print("\n[3/6] Testing RAG System...")
try:
    from agent import RAGSystem
    
    rag = RAGSystem()
    stats = rag.get_collection_stats()
    print("✓ RAG system initialized")
    print(f"  - Jobs: {stats['jobs']}")
    print(f"  - Courses: {stats['courses']}")
    print(f"  - Challenges: {stats['challenges']}")
    
    if sum(stats.values()) == 0:
        print("  ⚠ WARNING: No data in vector store")
        print("  Run: python scripts/init_data.py")
    
except Exception as e:
    print(f"✗ RAG system error: {e}")
    sys.exit(1)

# Test 4: Agent
print("\n[4/6] Testing Career Mentor Agent...")
try:
    from agent import CareerMentorAgent
    
    agent = CareerMentorAgent()
    print("✓ Agent initialized")
    print(f"  - Memory size: {len(agent.memory)}")
    
except Exception as e:
    print(f"✗ Agent error: {e}")
    sys.exit(1)

# Test 5: Tools
print("\n[5/6] Testing Tools...")
try:
    from agent import JobDescriptionParser, SkillGapAnalyzer, PracticeChallengeGenerator
    
    jd_parser = JobDescriptionParser()
    gap_analyzer = SkillGapAnalyzer()
    challenge_gen = PracticeChallengeGenerator()
    
    print("✓ All tools initialized")
    print("  - JD Parser: Ready")
    print("  - Skill Gap Analyzer: Ready")
    print("  - Challenge Generator: Ready")
    
except Exception as e:
    print(f"✗ Tools error: {e}")
    sys.exit(1)

# Test 6: Sample Data
print("\n[6/6] Testing Sample Data...")
try:
    from data.sample_profiles import SAMPLE_STUDENTS, SAMPLE_JOB_DESCRIPTIONS
    
    print("✓ Sample data loaded")
    print(f"  - Sample students: {len(SAMPLE_STUDENTS)}")
    print(f"  - Sample JDs: {len(SAMPLE_JOB_DESCRIPTIONS)}")
    
except Exception as e:
    print(f"✗ Sample data error: {e}")
    sys.exit(1)

# Summary
print("\n" + "=" * 70)
print("✅ All tests passed!")
print("=" * 70)

print("\nNext Steps:")
print("1. Ensure your Google AI API key is set in .env")
print("2. Run: python scripts/init_data.py (if you haven't already)")
print("3. Run: streamlit run app.py")
print("\nEnjoy using the Career Readiness Mentor!")
