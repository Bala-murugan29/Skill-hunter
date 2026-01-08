# Career Readiness Mentor - System Diagrams

## 1. High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                          │
│                        (Streamlit App)                          │
│                                                                 │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ │
│  │ Profile │ │   Job   │ │Learning │ │Practice │ │Progress │ │
│  │  Setup  │ │Analysis │ │ Roadmap │ │   Hub   │ │ Tracker │ │
│  └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘ │
└─────────────────────────┬───────────────────────────────────────┘
                          │
┌─────────────────────────▼───────────────────────────────────────┐
│                   CAREER MENTOR AGENT                           │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │
│  │   Memory     │  │   Planning   │  │  Reflection  │        │
│  │   System     │  │    Engine    │  │    Module    │        │
│  └──────────────┘  └──────────────┘  └──────────────┘        │
└─────────────────────────┬───────────────────────────────────────┘
                          │
          ┌───────────────┼───────────────┐
          │               │               │
┌─────────▼─────────┐ ┌──▼──────┐ ┌─────▼──────────┐
│   RAG SYSTEM      │ │  TOOLS  │ │   DATABASE     │
│   (ChromaDB)      │ │         │ │   (SQLite)     │
│                   │ │ • JD    │ │                │
│ • Job Descriptions│ │  Parser │ │ • Students     │
│ • Course Catalog  │ │ • Gap   │ │ • Plans        │
│ • Challenges      │ │  Analyzer│ │ • Progress     │
│                   │ │ • Practice│ │ • Sessions    │
│ [Vector Storage]  │ │  Gen    │ │ [Relational]   │
└───────────────────┘ └─────────┘ └────────────────┘
          │               │               │
          └───────────────┴───────────────┘
                          │
          ┌───────────────▼───────────────┐
          │      GOOGLE GEMINI AI         │
          │   • Gemini 1.5 Pro Model      │
          │   • Embedding Model           │
          └───────────────────────────────┘
```

## 2. User Journey Flow

```
START
  │
  ├──► 1. CREATE PROFILE
  │      • Enter personal info
  │      • List current skills
  │      • Set availability
  │      │
  │      └──► Profile stored in database
  │
  ├──► 2. PASTE JOB DESCRIPTION
  │      • Copy from job board
  │      • Paste into system
  │      │
  │      ├──► JD Parser extracts skills
  │      │
  │      └──► Skills categorized by importance
  │
  ├──► 3. GET SKILL GAP ANALYSIS
  │      • Compare profile vs. job
  │      • Calculate match score
  │      │
  │      ├──► Matching skills identified
  │      ├──► Missing skills prioritized
  │      └──► Learning time estimated
  │
  ├──► 4. GENERATE ROADMAP
  │      • Set target timeline
  │      • Agent plans learning path
  │      │
  │      ├──► RAG retrieves relevant courses
  │      ├──► Multi-phase plan created
  │      ├──► Milestones defined
  │      └──► Feasibility assessed
  │
  ├──► 5. PRACTICE SKILLS
  │      • Select skill to practice
  │      • Choose difficulty
  │      │
  │      ├──► AI generates challenges
  │      ├──► Complete practice
  │      └──► Track completion
  │
  └──► 6. TRACK PROGRESS
         • View completed items
         • See skill improvements
         • Get updated recommendations
         │
         └──► Agent reflects and adapts
```

## 3. Agentic Workflow

```
┌────────────────────────────────────────────────────────────┐
│                    USER REQUEST                            │
│  "Help me become a Full Stack Developer"                   │
└─────────────────────┬──────────────────────────────────────┘
                      │
┌─────────────────────▼──────────────────────────────────────┐
│                 AGENT REASONING                            │
│                                                            │
│  Step 1: UNDERSTAND CONTEXT                               │
│    • Check memory for user profile                        │
│    • Retrieve previous interactions                       │
│    • Load career goals and constraints                    │
│                                                            │
│  Step 2: ANALYZE CURRENT STATE                            │
│    • Tool: parse_job_description()                        │
│    • Tool: analyze_skill_gap()                            │
│    • Output: Missing skills, priorities                   │
│                                                            │
│  Step 3: PLAN LEARNING PATH                               │
│    • Break goal into phases                               │
│    • Tool: search_courses(missing_skills)                 │
│    • Create timeline with milestones                      │
│    • Validate feasibility                                 │
│                                                            │
│  Step 4: GENERATE PRACTICE                                │
│    • Tool: generate_challenges(priority_skills)           │
│    • Tailor difficulty to user level                      │
│    • Include learning objectives                          │
│                                                            │
│  Step 5: STORE & TRACK                                    │
│    • Save plan to database                                │
│    • Add to agent memory                                  │
│    • Set up progress tracking                             │
└─────────────────────┬──────────────────────────────────────┘
                      │
┌─────────────────────▼──────────────────────────────────────┐
│              PERIODIC REFLECTION                           │
│                                                            │
│  Trigger: User completes milestones                       │
│                                                            │
│  Agent analyzes:                                          │
│    • What's working? (high completion rate)               │
│    • What's not? (abandoned challenges)                   │
│    • Pace too fast/slow? (time tracking)                  │
│                                                            │
│  Agent adapts:                                            │
│    • Adjust difficulty                                    │
│    • Recommend additional resources                       │
│    • Modify timeline                                      │
│    • Provide encouragement                                │
└────────────────────────────────────────────────────────────┘
```

## 4. Tool Use Pattern

```
┌──────────────────────────────────────────┐
│         AGENT RECEIVES TASK              │
│  "Analyze this job description"          │
└─────────────────┬────────────────────────┘
                  │
    ┌─────────────▼─────────────┐
    │   AGENT SELECTS TOOL      │
    │   "I need JD Parser"      │
    └─────────────┬─────────────┘
                  │
    ┌─────────────▼─────────────┐
    │   TOOL: JD Parser         │
    │   parse_jd(text)          │
    └─────────────┬─────────────┘
                  │
    ┌─────────────▼─────────────┐
    │   OUTPUT: Structured Data │
    │   • Job title             │
    │   • Required skills       │
    │   • Experience level      │
    │   • Responsibilities      │
    └─────────────┬─────────────┘
                  │
    ┌─────────────▼─────────────┐
    │   AGENT SELECTS NEXT TOOL │
    │   "I need Gap Analyzer"   │
    └─────────────┬─────────────┘
                  │
    ┌─────────────▼─────────────┐
    │   TOOL: Gap Analyzer      │
    │   analyze_gap(profile, jd)│
    └─────────────┬─────────────┘
                  │
    ┌─────────────▼─────────────┐
    │   OUTPUT: Gap Analysis    │
    │   • Match score: 65%      │
    │   • Missing: React, Docker│
    │   • Priority: High        │
    └─────────────┬─────────────┘
                  │
    ┌─────────────▼─────────────┐
    │   AGENT SELECTS NEXT TOOL │
    │   "I need RAG System"     │
    └─────────────┬─────────────┘
                  │
    ┌─────────────▼─────────────┐
    │   TOOL: RAG System        │
    │   search_courses([React]) │
    └─────────────┬─────────────┘
                  │
    ┌─────────────▼─────────────┐
    │   OUTPUT: Courses         │
    │   • React Complete Guide  │
    │   • Udemy, 48 hours       │
    └─────────────┬─────────────┘
                  │
    ┌─────────────▼─────────────┐
    │   AGENT COMPLETES TASK    │
    │   Returns comprehensive   │
    │   analysis to user        │
    └───────────────────────────┘
```

## 5. Memory System

```
┌────────────────────────────────────────────────────────────┐
│                    MEMORY STRUCTURE                        │
│                                                            │
│  [Interaction 1] ────┐                                     │
│  Timestamp: T1       │                                     │
│  Type: profile_setup │                                     │
│  Data: {skills: [...]}│                                    │
│                      │                                     │
│  [Interaction 2] ────┤                                     │
│  Timestamp: T2       │                                     │
│  Type: skill_analysis│────► RECENT CONTEXT                │
│  Data: {gaps: [...]} │      (Last 5 interactions)         │
│                      │      Retrieved when needed         │
│  [Interaction 3] ────┤                                     │
│  Timestamp: T3       │                                     │
│  Type: roadmap_gen   │                                     │
│  Data: {plan: {...}} │                                     │
│                      │                                     │
│  [Interaction 4] ────┤                                     │
│  Timestamp: T4       │                                     │
│  Type: practice      │                                     │
│  Data: {completed}   │                                     │
│                      │                                     │
│  [Interaction 5] ────┘                                     │
│  Timestamp: T5       │                                     │
│  Type: reflection    │                                     │
│  Data: {insights}    │                                     │
└────────────────────────────────────────────────────────────┘
                           │
            ┌──────────────┴──────────────┐
            │                             │
    ┌───────▼────────┐          ┌────────▼──────┐
    │  PERSONALIZATION│          │  ADAPTATION   │
    │                │          │               │
    │  • Remember    │          │  • Avoid      │
    │    preferences │          │    repetition │
    │  • Track       │          │  • Adjust     │
    │    progress    │          │    difficulty │
    │  • Maintain    │          │  • Update     │
    │    context     │          │    recommendations│
    └────────────────┘          └───────────────┘
```

## 6. RAG System Flow

```
┌────────────────────────────────────────────────────────────┐
│                 RAG QUERY PROCESS                          │
└────────────────────────────────────────────────────────────┘

USER QUERY: "I need to learn React"
            │
            ├──► 1. GENERATE EMBEDDING
            │       • Google Embedding Model
            │       • Query: "Learn React"
            │       • Output: [0.23, -0.45, ...]
            │
            ├──► 2. SEMANTIC SEARCH
            │       • ChromaDB vector search
            │       • Compare with course embeddings
            │       • Rank by similarity
            │
            ├──► 3. RETRIEVE TOP MATCHES
            │       ┌──────────────────────┐
            │       │ Course 1: React Guide│ Score: 0.92
            │       │ Course 2: Frontend   │ Score: 0.87
            │       │ Course 3: JavaScript │ Score: 0.79
            │       └──────────────────────┘
            │
            ├──► 4. AUGMENT WITH CONTEXT
            │       • Add course metadata
            │       • Include provider info
            │       • Attach URLs
            │
            └──► 5. GENERATE RESPONSE
                    • Use retrieved context
                    • Cite sources
                    • Personalize to user

┌────────────────────────────────────────────────────────────┐
│               VECTOR STORE STRUCTURE                       │
│                                                            │
│  Collection: COURSES                                       │
│  ┌─────────────────────────────────────┐                 │
│  │ Document: "React Complete Guide..." │                 │
│  │ Embedding: [0.15, -0.32, 0.67, ...] │                 │
│  │ Metadata:                            │                 │
│  │   • title: "React Complete Guide"   │                 │
│  │   • provider: "Udemy"                │                 │
│  │   • skills: [React, JavaScript]     │                 │
│  │   • duration: 48 hours               │                 │
│  │   • level: intermediate              │                 │
│  │   • url: https://...                 │                 │
│  └─────────────────────────────────────┘                 │
└────────────────────────────────────────────────────────────┘
```

## 7. Data Model

```
┌──────────────────────────────────────────────────────────┐
│                    DATABASE SCHEMA                       │
└──────────────────────────────────────────────────────────┘

┌─────────────┐
│  STUDENTS   │
├─────────────┤
│ id (PK)     │
│ name        │───────┐
│ email       │       │
│ skills (JSON│       │ ONE-TO-MANY
│ education   │       │
│ experience  │       │
│ hours/week  │       │
└─────────────┘       │
                      │
        ┌─────────────▼─────────────┐
        │    LEARNING_PLANS         │
        ├───────────────────────────┤
        │ id (PK)                   │
        │ student_id (FK)           │────┐
        │ job_title                 │    │
        │ skill_gaps (JSON)         │    │ ONE-TO-MANY
        │ roadmap (JSON)            │    │
        │ total_weeks               │    │
        │ feasibility_score         │    │
        └───────────────────────────┘    │
                                         │
                    ┌────────────────────▼────────────────┐
                    │         MILESTONES                  │
                    ├─────────────────────────────────────┤
                    │ id (PK)                             │
                    │ learning_plan_id (FK)               │
                    │ phase_number                        │
                    │ phase_name                          │
                    │ focus_skills (JSON)                 │
                    │ resources (JSON)                    │
                    │ completion_status                   │
                    └─────────────────────────────────────┘

┌─────────────┐
│  STUDENTS   │
└─────┬───────┘
      │ ONE-TO-MANY
      │
┌─────▼──────────────┐
│ PROGRESS_RECORDS   │
├────────────────────┤
│ id (PK)            │
│ student_id (FK)    │
│ skill_name         │
│ proficiency_level  │
│ hours_practiced    │
│ last_practiced     │
└────────────────────┘

┌─────────────┐
│  STUDENTS   │
└─────┬───────┘
      │ ONE-TO-MANY
      │
┌─────▼──────────────┐
│ PRACTICE_SESSIONS  │
├────────────────────┤
│ id (PK)            │
│ student_id (FK)    │
│ session_type       │
│ title              │
│ skills (JSON)      │
│ difficulty         │
│ completion_status  │
│ score              │
│ reflection         │
└────────────────────┘
```

## 8. Evaluation Framework

```
┌────────────────────────────────────────────────────────────┐
│              EVALUATION METHODOLOGY                        │
└────────────────────────────────────────────────────────────┘

SKILL GAP ACCURACY
│
├─► Ground Truth: Expert-labeled JDs (50 samples)
│
├─► System Output: Agent-identified gaps
│
└─► Metrics:
     • Precision = TP / (TP + FP)
     • Recall = TP / (TP + FN)
     • F1 Score = 2 * (P * R) / (P + R)
     Target: F1 ≥ 0.82

ROADMAP FEASIBILITY
│
├─► Expert Review: 5 career counselors rate plans
│
├─► Pilot Study: 20 students follow for 4 weeks
│
└─► Metrics:
     • Time Accuracy = |actual - estimated| / actual
     • Completion Rate = completed / total
     • Feasibility Correlation with experts
     Target: ±25% time, 60% completion

PRACTICE QUALITY
│
├─► Relevance Assessment: Skill overlap analysis
│
├─► Difficulty Validation: Student ratings vs system
│
└─► Metrics:
     • Relevance Score (0-5)
     • Difficulty Correlation
     • Diversity Index
     Target: 4.0/5.0 relevance

USER SATISFACTION
│
├─► Survey: 8-question Likert scale (1-5)
│
├─► Qualitative: Open-ended feedback
│
└─► Metrics:
     • Overall Satisfaction
     • Usefulness Rating
     • Would Recommend %
     Target: 4.0/5.0 satisfaction
```

---

## Legend

```
┌─────┐
│ Box │  = Component or Module
└─────┘

  │      = Data Flow
  ▼      = Direction

(PK)     = Primary Key
(FK)     = Foreign Key
(JSON)   = JSON Data Type

ONE-TO-MANY = Relationship Type
```

---

## Quick Navigation

- **Architecture**: See Diagram 1
- **User Flow**: See Diagram 2
- **Agent Logic**: See Diagram 3
- **Tool Pattern**: See Diagram 4
- **Memory**: See Diagram 5
- **RAG**: See Diagram 6
- **Database**: See Diagram 7
- **Evaluation**: See Diagram 8

---

These diagrams provide a visual understanding of the Career Readiness Mentor system architecture, data flow, and key processes.
