# Career Readiness Mentor and Skill-Gap Navigator

An AI-powered agentic system that helps students map job descriptions to their skills and plan credible upskilling paths.

## Features

- **JD Parsing & Skill Extraction**: Automatically extracts required skills from job descriptions
- **Skill Gap Analysis**: Compares job requirements with student profiles
- **Personalized Roadmap**: Generates project/course roadmaps with milestones
- **Practice Generator**: Creates tailored coding challenges and behavioral prompts
- **Progress Tracking**: Monitors learning progress and updates recommendations
- **RAG System**: Retrieves relevant courses, tutorials, and resources
- **Memory & Reflection**: Agent maintains context and adapts over time

## Tech Stack

- **AI**: Google Gemini AI SDK
- **RAG**: ChromaDB for vector storage
- **Backend**: Python (Flask)
- **Frontend**: Streamlit (simple UI)
- **Database**: SQLite for progress tracking

## Architecture

```
┌─────────────────┐
│   Student       │
│   Dashboard     │
└────────┬────────┘
         │
┌────────▼────────┐
│  Career Mentor  │
│     Agent       │
└────────┬────────┘
         │
    ┌────┴────┬────────────┬────────────┐
    ▼         ▼            ▼            ▼
┌───────┐ ┌──────┐ ┌────────────┐ ┌──────────┐
│  JD   │ │ RAG  │ │  Roadmap   │ │ Practice │
│Parser │ │Engine│ │  Planner   │ │Generator │
└───────┘ └──────┘ └────────────┘ └──────────┘
```

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up your Google AI API key:
```bash
export GOOGLE_API_KEY="your-api-key-here"
```

3. Initialize the database and vector store:
```bash
python scripts/init_data.py
```

4. Run the application:
```bash
streamlit run app.py
```

## Usage

1. **Upload Resume/Profile**: Enter your skills, education, and experience
2. **Paste Job Description**: Add the target job posting
3. **Get Analysis**: Receive skill gap analysis and recommendations
4. **View Roadmap**: See personalized learning path with milestones
5. **Practice**: Access tailored coding challenges and interview prep
6. **Track Progress**: Monitor completion and get updated recommendations

## Ethics & Privacy

- No PII stored without explicit consent
- All retrieved content includes source citations
- Safety filters prevent inappropriate content
- Realistic timelines and feasibility checks
- No hallucinated credentials or certifications

## Evaluation Metrics

- Skill gap mapping accuracy
- Plan feasibility scores
- User satisfaction ratings
- Practice diversity
- Progress on challenges

## License

MIT License
