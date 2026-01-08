"""
Configuration settings for the Career Mentor Agent
"""
import os
from dotenv import load_dotenv

load_dotenv()

# OpenRouter Configuration (replaces Google AI)
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")

# Model Settings
# Available models: claude-3-5-sonnet, claude-opus, gpt-4-turbo, deepseek/deepseek-r1-0528:free
MODEL_NAME = "deepseek/deepseek-r1-0528:free"
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
EMBEDDING_MODEL = "text-embedding-3-small"  # Using OpenAI embeddings via OpenRouter
TEMPERATURE = 0.7
MAX_OUTPUT_TOKENS = 2048

# Vector Store Settings
CHROMA_PERSIST_DIRECTORY = os.getenv("CHROMA_PERSIST_DIRECTORY", "./data/chroma_db")
COLLECTION_JOBS = "job_descriptions"
COLLECTION_COURSES = "course_catalog"
COLLECTION_CHALLENGES = "coding_challenges"

# Database Settings
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///career_mentor.db")

# Agent Settings
MAX_PLANNING_STEPS = 10
MAX_REFLECTION_ITERATIONS = 3
SKILL_MATCH_THRESHOLD = 0.7

# Safety Settings
ENABLE_PII_DETECTION = os.getenv("ENABLE_PII_DETECTION", "True") == "True"
ENABLE_CONTENT_FILTERING = os.getenv("ENABLE_CONTENT_FILTERING", "True") == "True"

# Application Settings
APP_NAME = os.getenv("APP_NAME", "Career Readiness Mentor")
DEBUG = os.getenv("DEBUG", "False") == "True"
MAX_REQUESTS_PER_MINUTE = int(os.getenv("MAX_REQUESTS_PER_MINUTE", "10"))

# Roadmap Settings
DEFAULT_ROADMAP_WEEKS = 12
MIN_ROADMAP_WEEKS = 4
MAX_ROADMAP_WEEKS = 52
HOURS_PER_WEEK = 10

# Practice Settings
CHALLENGES_PER_SKILL = 3
BEHAVIORAL_QUESTIONS_PER_ROLE = 5
