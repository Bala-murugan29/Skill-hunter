# Career Readiness Mentor - Setup Guide

## Prerequisites

- Python 3.8 or higher
- Google AI API Key (Gemini)
- pip package manager

## Installation Steps

### 1. Clone or Download the Project

```bash
cd "d:\Ai ignite\career-mentor"
```

### 2. Create a Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

1. Copy the example environment file:
```bash
copy .env.example .env
```

2. Edit `.env` and add your Google AI API key:
```
GOOGLE_API_KEY=your_actual_api_key_here
```

**To get a Google AI API key:**
- Visit: https://makersuite.google.com/app/apikey
- Sign in with your Google account
- Click "Create API Key"
- Copy the key to your `.env` file

### 5. Initialize the Database and Sample Data

```bash
python scripts/init_data.py
```

This will:
- Create the SQLite database
- Initialize the vector store (ChromaDB)
- Populate with sample job descriptions, courses, and coding challenges

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser at `http://localhost:8501`

## Project Structure

```
career-mentor/
├── agent/                  # AI agent components
│   ├── core_agent.py      # Main agent with memory and planning
│   ├── rag_system.py      # RAG system with ChromaDB
│   └── tools.py           # JD parser, gap analyzer, challenge generator
├── database/              # Database models and persistence
│   └── models.py          # SQLAlchemy models
├── data/                  # Sample data
│   ├── chroma_db/         # Vector store (auto-created)
│   └── sample_profiles.py # Sample student profiles
├── scripts/               # Utility scripts
│   └── init_data.py       # Data initialization
├── app.py                 # Main Streamlit application
├── config.py              # Configuration settings
└── requirements.txt       # Python dependencies
```

## Features

### 1. Profile Setup
- Enter your skills, education, and experience
- Set learning availability (hours per week)
- Define career interests

### 2. Job Analysis
- Paste any job description
- AI extracts required skills automatically
- Get detailed skill gap analysis
- Receive match score and readiness assessment

### 3. Learning Roadmap
- Personalized multi-phase learning plan
- Specific course recommendations with links
- Milestone tracking
- Realistic timelines based on availability

### 4. Practice Hub
- **Coding Challenges**: AI-generated practice problems
- **Behavioral Questions**: Interview preparation with STAR framework
- **System Design**: Architecture problems with evaluation criteria

### 5. Progress Tracker
- Monitor completed challenges
- Track skill development
- View learning statistics

## Usage Tips

1. **Start with Profile**: Set up your profile first for personalized recommendations

2. **Use Real Job Descriptions**: Paste actual JDs from job boards for accurate analysis

3. **Custom Timelines**: Adjust the roadmap duration based on your availability

4. **Practice Regularly**: Use the Practice Hub to reinforce learning

5. **Review Reflections**: Check the agent's progress reflections for insights

## Troubleshooting

### API Key Issues
If you see "API Key not configured":
- Ensure `.env` file exists in the project root
- Verify the API key is correct
- Restart the application

### Database Errors
If you encounter database issues:
```bash
# Delete the database and reinitialize
del career_mentor.db
python scripts/init_data.py
```

### Vector Store Issues
If ChromaDB has problems:
```bash
# Delete and recreate
rmdir /s data\chroma_db
python scripts/init_data.py
```

### Import Errors
If packages are missing:
```bash
pip install -r requirements.txt --upgrade
```

## Configuration

Edit `config.py` to customize:
- Model settings (temperature, tokens)
- Timeline constraints (min/max weeks)
- Practice settings (challenges per skill)
- Safety and privacy features

## Data Privacy

- Student data stored locally in SQLite
- No data sent to external servers (except Google AI API)
- PII detection enabled by default
- Can be run completely offline (except AI calls)

## Extending the System

### Adding More Courses
Edit `scripts/init_data.py` and add to `SAMPLE_COURSES`

### Adding Challenge Templates
Edit `scripts/init_data.py` and add to `SAMPLE_CHALLENGES`

### Custom Job Descriptions
Add to `SAMPLE_JOBS` or use the paste feature in the UI

## Support

For issues or questions:
1. Check this guide first
2. Review the code comments
3. Check Google AI API documentation
4. Verify all dependencies are installed

## Next Steps

1. Set up your profile
2. Analyze a job description
3. Generate your learning roadmap
4. Start practicing!

Good luck on your career journey! 🚀
