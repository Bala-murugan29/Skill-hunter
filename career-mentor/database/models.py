"""
Database models for storing student profiles and progress
"""
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, JSON, Text, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import config

Base = declarative_base()


class Student(Base):
    """Student profile"""
    __tablename__ = 'students'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)
    email = Column(String(200), unique=True)
    education = Column(String(500))
    experience_level = Column(String(50))
    current_role = Column(String(200))
    skills = Column(JSON)  # List of skills
    interests = Column(JSON)  # List of interests
    hours_per_week = Column(Integer, default=10)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    learning_plans = relationship("LearningPlan", back_populates="student")
    progress_records = relationship("ProgressRecord", back_populates="student")
    practice_sessions = relationship("PracticeSession", back_populates="student")


class LearningPlan(Base):
    """Student's learning roadmap"""
    __tablename__ = 'learning_plans'
    
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('students.id'))
    job_title = Column(String(200))
    target_company = Column(String(200))
    skill_gaps = Column(JSON)  # List of skills to learn
    roadmap = Column(JSON)  # Full roadmap structure
    total_weeks = Column(Integer)
    start_date = Column(DateTime, default=datetime.utcnow)
    target_end_date = Column(DateTime)
    status = Column(String(50), default='active')  # active, completed, paused
    feasibility_score = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    student = relationship("Student", back_populates="learning_plans")
    milestones = relationship("Milestone", back_populates="learning_plan")


class Milestone(Base):
    """Milestones within a learning plan"""
    __tablename__ = 'milestones'
    
    id = Column(Integer, primary_key=True)
    learning_plan_id = Column(Integer, ForeignKey('learning_plans.id'))
    phase_number = Column(Integer)
    phase_name = Column(String(200))
    focus_skills = Column(JSON)
    resources = Column(JSON)
    deliverables = Column(JSON)
    target_date = Column(DateTime)
    completion_status = Column(String(50), default='not_started')  # not_started, in_progress, completed
    completion_date = Column(DateTime)
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    learning_plan = relationship("LearningPlan", back_populates="milestones")


class ProgressRecord(Base):
    """Track student progress on skills and courses"""
    __tablename__ = 'progress_records'
    
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('students.id'))
    skill_name = Column(String(200))
    proficiency_level = Column(String(50))  # beginner, intermediate, advanced
    hours_practiced = Column(Float, default=0)
    last_practiced = Column(DateTime)
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    student = relationship("Student", back_populates="progress_records")


class PracticeSession(Base):
    """Record practice sessions (coding challenges, projects)"""
    __tablename__ = 'practice_sessions'
    
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('students.id'))
    session_type = Column(String(50))  # coding_challenge, behavioral_practice, project, course
    title = Column(String(300))
    description = Column(Text)
    skills_practiced = Column(JSON)
    difficulty = Column(String(50))
    duration_minutes = Column(Integer)
    completion_status = Column(String(50))  # completed, in_progress, abandoned
    score = Column(Float)  # Optional score/rating
    reflection = Column(Text)  # Student's reflection
    session_date = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    student = relationship("Student", back_populates="practice_sessions")


class AgentMemory(Base):
    """Store agent's memory and reflections"""
    __tablename__ = 'agent_memory'
    
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('students.id'))
    interaction_type = Column(String(100))
    content = Column(JSON)
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    student = relationship("Student")


# Database initialization
def init_database():
    """Initialize the database"""
    engine = create_engine(config.DATABASE_URL)
    Base.metadata.create_all(engine)
    return engine


def get_session():
    """Get a database session"""
    engine = create_engine(config.DATABASE_URL)
    Session = sessionmaker(bind=engine)
    return Session()
