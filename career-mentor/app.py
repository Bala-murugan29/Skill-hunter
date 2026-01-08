"""
Career Readiness Mentor - Main Streamlit Application
"""
import streamlit as st
import sys
import os
from datetime import datetime, timedelta
import json

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agent import CareerMentorAgent, RAGSystem, JobDescriptionParser, SkillGapAnalyzer, PracticeChallengeGenerator, ResumeParser
# Database disabled - using in-memory session state only
# from database import Student, LearningPlan, ProgressRecord, PracticeSession, get_session
import config

# Page configuration
st.set_page_config(
    page_title="Career Readiness Mentor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .skill-badge {
        background-color: #e1f5ff;
        color: #01579b;
        padding: 0.3rem 0.8rem;
        border-radius: 1rem;
        margin: 0.2rem;
        display: inline-block;
        font-size: 0.9rem;
    }
    .success-box {
        background-color: #d4edda;
        border-left: 4px solid #28a745;
        padding: 1rem;
        margin: 1rem 0;
    }
    .warning-box {
        background-color: #fff3cd;
        border-left: 4px solid #ffc107;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'agent' not in st.session_state:
    st.session_state.agent = CareerMentorAgent()
if 'rag' not in st.session_state:
    st.session_state.rag = RAGSystem()
if 'jd_parser' not in st.session_state:
    st.session_state.jd_parser = JobDescriptionParser()
if 'gap_analyzer' not in st.session_state:
    st.session_state.gap_analyzer = SkillGapAnalyzer()
if 'challenge_gen' not in st.session_state:
    st.session_state.challenge_gen = PracticeChallengeGenerator()
if 'resume_parser' not in st.session_state:
    st.session_state.resume_parser = ResumeParser()
if 'student_profile' not in st.session_state:
    st.session_state.student_profile = None
if 'parsed_jd' not in st.session_state:
    st.session_state.parsed_jd = None
if 'gap_analysis' not in st.session_state:
    st.session_state.gap_analysis = None
if 'roadmap' not in st.session_state:
    st.session_state.roadmap = None
if 'auto_filled' not in st.session_state:
    st.session_state.auto_filled = {}


def main():
    """Main application"""
    st.markdown('<h1 class="main-header">🎓 Career Readiness Mentor</h1>', unsafe_allow_html=True)
    st.markdown("**AI-Powered Skill Gap Analysis & Learning Path Planning**")
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.radio(
        "Go to",
        ["Home", "Profile Setup", "Job Analysis", "Learning Roadmap", "Practice Hub", "Progress Tracker"]
    )
    
    # Display API key warning if not set
    if not config.OPENROUTER_API_KEY:
        st.sidebar.warning("⚠️ OpenRouter API key not configured. Please set OPENROUTER_API_KEY in your .env file.")
    
    # Route to pages
    if page == "Home":
        show_home()
    elif page == "Profile Setup":
        show_profile_setup()
    elif page == "Job Analysis":
        show_job_analysis()
    elif page == "Learning Roadmap":
        show_learning_roadmap()
    elif page == "Practice Hub":
        show_practice_hub()
    elif page == "Progress Tracker":
        show_progress_tracker()


def show_home():
    """Home page"""
    st.header("Welcome to Your Career Mentor! 🚀")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("What We Do")
        st.write("""
        Your AI-powered career mentor helps you:
        
        ✅ **Analyze Job Descriptions** - Extract required skills automatically
        
        ✅ **Identify Skill Gaps** - Compare your profile with job requirements
        
        ✅ **Create Learning Roadmaps** - Get personalized study plans with timelines
        
        ✅ **Generate Practice** - Access tailored coding challenges and interview prep
        
        ✅ **Track Progress** - Monitor your learning journey and achievements
        """)
    
    with col2:
        st.subheader("How It Works")
        st.write("""
        1. **Setup Your Profile** - Tell us about your skills and experience
        
        2. **Paste a Job Description** - Find a role you're interested in
        
        3. **Get Analysis** - See your skill gaps and match score
        
        4. **Follow Your Roadmap** - Complete milestones at your pace
        
        5. **Practice & Improve** - Work on challenges and track progress
        """)
    
    st.divider()
    
    st.subheader("Quick Stats")
    
    col1, col2, col3, col4 = st.columns(4)
    
    stats = st.session_state.rag.get_collection_stats()
    
    with col1:
        st.metric("Job Templates", stats.get('jobs', 0))
    with col2:
        st.metric("Course Catalog", stats.get('courses', 0))
    with col3:
        st.metric("Practice Challenges", stats.get('challenges', 0))
    with col4:
        st.metric("Active Students", "Demo Mode")
    
    st.divider()
    
    st.info("👈 Get started by setting up your profile in the sidebar!")


def show_profile_setup():
    """Profile setup page"""
    st.header("Student Profile Setup")
    
    # Resume Upload Section
    st.subheader("📄 Upload Resume (Optional)")
    st.write("Upload your resume to automatically extract all your information and skills.")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        resume_file = st.file_uploader(
            "Choose a resume file",
            type=["pdf", "docx", "txt"],
            help="Supported formats: PDF, DOCX, TXT"
        )
    
    with col2:
        if resume_file is not None:
            st.write("")  # Spacing
            if st.button("📥 Extract from Resume", use_container_width=True):
                with st.spinner("📋 Analyzing your resume..."):
                    try:
                        # Extract text based on file type
                        if resume_file.type == "application/pdf":
                            resume_text = st.session_state.resume_parser.extract_text_from_pdf(resume_file)
                        elif resume_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
                            resume_text = st.session_state.resume_parser.extract_text_from_docx(resume_file)
                        else:  # txt
                            resume_text = resume_file.getvalue().decode("utf-8")
                        
                        if resume_text.strip():
                            # Parse resume using AI
                            resume_data = st.session_state.resume_parser.parse_resume(resume_text)
                            
                            # Store parsed resume in session and auto-fill profile
                            st.session_state.resume_data = resume_data
                            
                            # Extract experience level from years or text
                            extracted_experience = resume_data.get('experience_level', 'Mid (3-5 years)').lower()
                            experience_mapping = {
                                'entry': 'Entry Level',
                                'junior': 'Junior (1-2 years)',
                                'mid': 'Mid (3-5 years)',
                                'senior': 'Senior (5+ years)',
                                'lead': 'Senior (5+ years)'
                            }
                            mapped_experience = 'Mid (3-5 years)'
                            for key, val in experience_mapping.items():
                                if key in extracted_experience:
                                    mapped_experience = val
                                    break
                            
                            # Auto-populate session state with extracted data
                            st.session_state.auto_filled = {
                                'name': resume_data.get('name', '').strip(),
                                'email': resume_data.get('email', '').strip(),
                                'education': resume_data.get('summary', '').strip()[:100],
                                'experience': mapped_experience,
                                'current_role': ', '.join([exp.get('job_title', '') for exp in resume_data.get('experience', [])])[:100] if resume_data.get('experience') else '',
                                'skills': ', '.join(resume_data.get('skills', [])),
                                'hours_per_week': 10  # Default value
                            }
                            
                            st.success("✅ Resume parsed successfully! Profile form auto-filled below.")
                            
                            # Display extracted summary
                            with st.expander("📊 View Extracted Information", expanded=True):
                                col_a, col_b = st.columns(2)
                                with col_a:
                                    if resume_data.get('name'):
                                        st.write(f"**Name:** {resume_data['name']}")
                                    if resume_data.get('email'):
                                        st.write(f"**Email:** {resume_data['email']}")
                                    if resume_data.get('phone'):
                                        st.write(f"**Phone:** {resume_data['phone']}")
                                    if resume_data.get('experience_level'):
                                        st.write(f"**Experience Level:** {resume_data['experience_level']}")
                                
                                with col_b:
                                    if resume_data.get('years_of_experience'):
                                        st.write(f"**Years of Experience:** {resume_data['years_of_experience']}")
                                    if resume_data.get('education'):
                                        st.write(f"**Education:** {resume_data['education'][0].get('degree', 'N/A') if resume_data['education'] else 'N/A'}")
                                
                                # Display extracted skills
                                st.write("**✨ Extracted Skills:**")
                                if resume_data.get('skills'):
                                    skills_html = "".join([f'<span class="skill-badge">{skill}</span>' for skill in resume_data['skills'][:15]])
                                    st.markdown(skills_html, unsafe_allow_html=True)
                                    if len(resume_data.get('skills', [])) > 15:
                                        st.caption(f"... and {len(resume_data['skills']) - 15} more skills")
                                
                                # Display skills by category
                                if resume_data.get('skills_categories'):
                                    st.write("**Skills by Category:**")
                                    categories = resume_data['skills_categories']
                                    col_c1, col_c2 = st.columns(2)
                                    
                                    with col_c1:
                                        if categories.get('programming_languages'):
                                            st.write("**Programming Languages:**", ", ".join(categories['programming_languages']))
                                        if categories.get('frameworks_libraries'):
                                            st.write("**Frameworks & Libraries:**", ", ".join(categories['frameworks_libraries']))
                                    
                                    with col_c2:
                                        if categories.get('tools_platforms'):
                                            st.write("**Tools & Platforms:**", ", ".join(categories['tools_platforms']))
                                        if categories.get('soft_skills'):
                                            st.write("**Soft Skills:**", ", ".join(categories['soft_skills']))
                        else:
                            st.error("❌ Could not extract text from the resume. Please try another file.")
                    
                    except Exception as e:
                        st.error(f"❌ Error processing resume: {str(e)}")
    
    st.divider()
    
    # Auto-filled Profile Form
    st.subheader("📝 Your Profile")
    
    with st.form("profile_form"):
        col1, col2 = st.columns(2)
        
        # Get default values from auto-filled data or session
        default_name = st.session_state.auto_filled.get('name', '') if hasattr(st.session_state, 'auto_filled') else ""
        default_email = st.session_state.auto_filled.get('email', '') if hasattr(st.session_state, 'auto_filled') else ""
        default_education = st.session_state.auto_filled.get('education', '') if hasattr(st.session_state, 'auto_filled') else ""
        default_experience = st.session_state.auto_filled.get('experience', 'Mid (3-5 years)') if hasattr(st.session_state, 'auto_filled') else 'Mid (3-5 years)'
        default_current_role = st.session_state.auto_filled.get('current_role', '') if hasattr(st.session_state, 'auto_filled') else ""
        default_hours = st.session_state.auto_filled.get('hours_per_week', 10) if hasattr(st.session_state, 'auto_filled') else 10
        default_skills = st.session_state.auto_filled.get('skills', '') if hasattr(st.session_state, 'auto_filled') else ""
        
        with col1:
            name = st.text_input("Full Name *", value=default_name, placeholder="John Doe")
            email = st.text_input("Email", value=default_email, placeholder="john@example.com")
            education = st.text_input("Education", value=default_education, placeholder="B.S. Computer Science")
            experience = st.selectbox("Experience Level", ["Entry Level", "Junior (1-2 years)", "Mid (3-5 years)", "Senior (5+ years)"], 
                                     index=["Entry Level", "Junior (1-2 years)", "Mid (3-5 years)", "Senior (5+ years)"].index(default_experience) if default_experience in ["Entry Level", "Junior (1-2 years)", "Mid (3-5 years)", "Senior (5+ years)"] else 2)
        
        with col2:
            current_role = st.text_input("Current Role", value=default_current_role, placeholder="Student / Software Developer")
            hours_per_week = st.slider("Available Hours per Week", 5, 40, default_hours)
        
        st.subheader("Your Skills")
        st.write("Enter your current skills (comma-separated)")
        skills_input = st.text_area(
            "Skills",
            value=default_skills,
            placeholder="Python, JavaScript, SQL, Git, Problem Solving, Communication",
            height=100
        )

        
        st.subheader("Career Interests")
        interests_input = st.text_area(
            "Interests",
            placeholder="Web Development, Machine Learning, Cloud Computing",
            height=80
        )
        
        submitted = st.form_submit_button("Save Profile", type="primary", use_container_width=True)
        
        if submitted:
            if not name:
                st.error("Please enter your name")
            else:
                skills = [s.strip() for s in skills_input.split(",") if s.strip()]
                interests = [i.strip() for i in interests_input.split(",") if i.strip()]
                
                st.session_state.student_profile = {
                    "name": name,
                    "email": email,
                    "education": education,
                    "experience": experience,
                    "current_role": current_role,
                    "skills": skills,
                    "interests": interests,
                    "hours_per_week": hours_per_week
                }
                
                st.success("✅ Profile saved successfully!")
                st.balloons()
    
    # Display current profile
    if st.session_state.student_profile:
        st.divider()
        st.subheader("Current Profile")
        
        profile = st.session_state.student_profile
        
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**Name:** {profile['name']}")
            st.write(f"**Education:** {profile['education']}")
            st.write(f"**Experience:** {profile['experience']}")
        with col2:
            st.write(f"**Current Role:** {profile['current_role']}")
            st.write(f"**Available Hours:** {profile['hours_per_week']} hrs/week")
        
        st.write("**Skills:**")
        skills_html = "".join([f'<span class="skill-badge">{skill}</span>' for skill in profile['skills']])
        st.markdown(skills_html, unsafe_allow_html=True)


def show_job_analysis():
    """Job analysis page"""
    st.header("Job Description Analysis")
    
    if not st.session_state.student_profile:
        st.warning("⚠️ Please set up your profile first!")
        return
    
    st.write("Paste a job description below to analyze skill requirements and get personalized recommendations.")
    
    # Sample JD selector
    use_sample = st.checkbox("Use a sample job description")
    
    if use_sample:
        sample_jobs = st.session_state.rag.search_similar_jobs("software developer", n_results=5)
        if sample_jobs:
            job_titles = [j['metadata'].get('title', 'Unknown') for j in sample_jobs]
            selected_idx = st.selectbox("Select a sample job", range(len(job_titles)), format_func=lambda x: job_titles[x])
            jd_text = sample_jobs[selected_idx]['document']
        else:
            st.info("No sample jobs available. Using default.")
            jd_text = "Full Stack Developer\n\nRequired Skills: Python, JavaScript, React, Node.js, SQL, Git"
    else:
        jd_text = st.text_area("Job Description *", height=300, placeholder="Paste the full job description here...")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        parse_button = st.button("🔍 Analyze Job", type="primary", use_container_width=True)
    
    if parse_button and jd_text:
        with st.spinner("Analyzing job description..."):
            try:
                # Parse job description
                parsed_jd = st.session_state.jd_parser.parse_jd(jd_text)
                st.session_state.parsed_jd = parsed_jd
                
                # Analyze skill gap
                gap_analysis = st.session_state.gap_analyzer.analyze_gap(
                    st.session_state.student_profile,
                    parsed_jd
                )
                st.session_state.gap_analysis = gap_analysis
                
                st.success("✅ Analysis complete!")
                
            except Exception as e:
                st.error(f"Error analyzing job: {str(e)}")
                return
    
    # Display results
    if st.session_state.parsed_jd and st.session_state.gap_analysis:
        st.divider()
        
        parsed_jd = st.session_state.parsed_jd
        gap_analysis = st.session_state.gap_analysis
        
        # Job info
        st.subheader("📋 Job Information")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Job Title", parsed_jd.get('job_title', 'N/A'))
        with col2:
            st.metric("Experience Level", parsed_jd.get('experience_level', 'N/A').title())
        with col3:
            match_score = gap_analysis.get('overall_match_score', 0)
            st.metric("Match Score", f"{match_score*100:.0f}%")
        
        # Skill gap visualization
        st.subheader("🎯 Skill Gap Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**✅ Your Strengths**")
            matching_skills = gap_analysis.get('matching_skills', [])
            if matching_skills:
                for skill in matching_skills[:5]:
                    st.write(f"- {skill.get('skill', 'Unknown')}")
            else:
                st.write("No matching skills found")
        
        with col2:
            st.write("**📚 Skills to Learn**")
            missing_skills = gap_analysis.get('missing_skills', [])
            if missing_skills:
                for skill in missing_skills[:5]:
                    importance = skill.get('importance', 'medium')
                    st.write(f"- {skill.get('skill', 'Unknown')} ({importance})")
            else:
                st.write("No skill gaps - you're ready!")
        
        # Readiness assessment
        st.divider()
        readiness = gap_analysis.get('readiness_level', 'needs_preparation')
        
        if readiness == 'ready':
            st.markdown('<div class="success-box"><strong>🎉 You\'re Ready!</strong><br>Your skills match this role well. Consider applying!</div>', unsafe_allow_html=True)
        elif readiness == 'almost_ready':
            st.markdown('<div class="success-box"><strong>💪 Almost There!</strong><br>A bit more preparation and you\'ll be ready to apply.</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="warning-box"><strong>📖 Time to Learn!</strong><br>Focus on the priority skills below to increase your readiness.</div>', unsafe_allow_html=True)
        
        # Recommendations
        st.subheader("💡 Recommendations")
        recommendations = gap_analysis.get('recommendations', [])
        for rec in recommendations:
            st.write(f"- {rec}")
        
        # Generate roadmap button
        if st.button("📅 Create Learning Roadmap", type="primary"):
            st.session_state.page_redirect = "Learning Roadmap"
            st.rerun()


def show_learning_roadmap():
    """Learning roadmap page"""
    st.header("Personalized Learning Roadmap")
    
    if not st.session_state.student_profile:
        st.warning("⚠️ Please set up your profile first!")
        return
    
    if not st.session_state.gap_analysis:
        st.warning("⚠️ Please analyze a job description first!")
        return
    
    # Roadmap generation
    if not st.session_state.roadmap:
        st.write("Configure your learning roadmap:")
        
        timeline_weeks = st.slider("Target Timeline (weeks)", 
                                   config.MIN_ROADMAP_WEEKS, 
                                   config.MAX_ROADMAP_WEEKS, 
                                   config.DEFAULT_ROADMAP_WEEKS)
        
        if st.button("🚀 Generate Roadmap", type="primary"):
            with st.spinner("Creating your personalized roadmap..."):
                try:
                    gap_analysis = st.session_state.gap_analysis
                    priority_skills = gap_analysis.get('priority_skills_to_learn', [])
                    
                    roadmap = st.session_state.agent.plan_learning_path(
                        skill_gaps=priority_skills,
                        student_profile=st.session_state.student_profile,
                        target_timeline_weeks=timeline_weeks
                    )
                    
                    st.session_state.roadmap = roadmap
                    st.success("✅ Roadmap created!")
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"Error creating roadmap: {str(e)}")
    
    # Display roadmap
    if st.session_state.roadmap:
        roadmap = st.session_state.roadmap
        
        # Overview
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Duration", f"{roadmap.get('total_weeks', 0)} weeks")
        with col2:
            st.metric("Phases", len(roadmap.get('phases', [])))
        with col3:
            st.metric("Feasibility", f"{roadmap.get('feasibility_score', 0)*100:.0f}%")
        
        st.divider()
        
        # Phases
        phases = roadmap.get('phases', [])
        for phase in phases:
            with st.expander(f"📌 Phase {phase.get('phase_number', 0)}: {phase.get('phase_name', 'Unknown')}", expanded=True):
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.write(f"**Duration:** {phase.get('duration_weeks', 0)} weeks")
                    st.write(f"**Focus Skills:**")
                    for skill in phase.get('focus_skills', []):
                        st.write(f"- {skill}")
                
                with col2:
                    st.write("**Milestones:**")
                    for milestone in phase.get('milestones', []):
                        st.write(f"✓ {milestone}")
                
                st.write("**📚 Learning Resources:**")
                resources = phase.get('resources', [])
                
                if resources:
                    for resource in resources:
                        res_type = resource.get('type', 'resource')
                        res_name = resource.get('name', 'Unknown')
                        res_source = resource.get('source', '')
                        res_hours = resource.get('estimated_hours', 0)
                        res_url = resource.get('url', '')
                        
                        st.write(f"- **{res_name}** ({res_type}) - {res_source} - ~{res_hours}h")
                        if res_url:
                            st.write(f"  [Link]({res_url})")
                else:
                    st.write("No specific resources listed")
                
                st.write("**🎯 Practice Requirements:**")
                for practice in phase.get('practice_requirements', []):
                    st.write(f"- {practice}")
        
        st.divider()
        
        st.subheader("📊 Success Metrics")
        for metric in roadmap.get('success_metrics', []):
            st.write(f"- {metric}")
        
        if roadmap.get('notes'):
            st.info(f"**Note:** {roadmap['notes']}")


def show_practice_hub():
    """Practice hub page"""
    st.header("Practice Hub")
    
    tab1, tab2, tab3 = st.tabs(["📝 Coding Challenges", "💬 Behavioral Questions", "🏗️ System Design"])
    
    with tab1:
        st.subheader("Coding Challenges")
        
        col1, col2 = st.columns(2)
        with col1:
            skills_for_practice = st.multiselect(
                "Select skills to practice",
                ["Python", "JavaScript", "Data Structures", "Algorithms", "SQL", "React", "System Design"]
            )
        with col2:
            difficulty = st.selectbox("Difficulty", ["easy", "medium", "hard"])
        
        if st.button("Generate Challenges"):
            if not skills_for_practice:
                st.warning("Please select at least one skill")
            else:
                with st.spinner("Generating challenges..."):
                    try:
                        challenges = st.session_state.challenge_gen.generate_coding_challenges(
                            skills=skills_for_practice,
                            difficulty=difficulty,
                            count=3
                        )
                        
                        for i, challenge in enumerate(challenges, 1):
                            with st.expander(f"Challenge {i}: {challenge.get('title', 'Unnamed')}", expanded=(i==1)):
                                st.write(f"**Difficulty:** {challenge.get('difficulty', 'medium')}")
                                st.write(f"**Skills:** {', '.join(challenge.get('skills_practiced', []))}")
                                st.write(f"**Time:** ~{challenge.get('estimated_time_minutes', 30)} minutes")
                                
                                st.write("**Problem:**")
                                st.write(challenge.get('description', 'No description'))
                                
                                st.write("**Example:**")
                                st.code(f"Input: {challenge.get('example_input', '')}\nOutput: {challenge.get('example_output', '')}")
                                
                                if challenge.get('hints'):
                                    with st.expander("💡 Hints"):
                                        for hint in challenge['hints']:
                                            st.write(f"- {hint}")
                    
                    except Exception as e:
                        st.error(f"Error generating challenges: {str(e)}")
    
    with tab2:
        st.subheader("Behavioral Interview Questions")
        
        job_role = st.text_input("Job Role", "Software Engineer")
        
        if st.button("Generate Questions"):
            with st.spinner("Generating questions..."):
                try:
                    questions = st.session_state.challenge_gen.generate_behavioral_questions(
                        job_role=job_role,
                        count=5
                    )
                    
                    for i, q in enumerate(questions, 1):
                        with st.expander(f"Question {i}", expanded=(i==1)):
                            st.write(f"**Category:** {q.get('category', 'general')}")
                            st.write(f"**Question:** {q.get('question', '')}")
                            
                            st.write("**What to assess:** " + q.get('what_to_assess', ''))
                            
                            st.write("**STAR Framework Guide:**")
                            star = q.get('star_framework_guide', {})
                            st.write(f"- **S**ituation: {star.get('situation', '')}")
                            st.write(f"- **T**ask: {star.get('task', '')}")
                            st.write(f"- **A**ction: {star.get('action', '')}")
                            st.write(f"- **R**esult: {star.get('result', '')}")
                
                except Exception as e:
                    st.error(f"Error generating questions: {str(e)}")
    
    with tab3:
        st.subheader("System Design Practice")
        
        level = st.selectbox("Your Level", ["junior", "mid", "senior"])
        
        if st.button("Get System Design Problem"):
            with st.spinner("Generating problem..."):
                try:
                    problem = st.session_state.challenge_gen.generate_system_design_prompt(level)
                    
                    st.write("**Problem:**")
                    st.write(problem.get('problem_statement', ''))
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.write("**Functional Requirements:**")
                        for req in problem.get('requirements', {}).get('functional', []):
                            st.write(f"- {req}")
                    
                    with col2:
                        st.write("**Non-Functional Requirements:**")
                        for req in problem.get('requirements', {}).get('non_functional', []):
                            st.write(f"- {req}")
                    
                    st.write("**Scale:**")
                    scale = problem.get('scale_parameters', {})
                    st.write(f"- Users: {scale.get('users', 'N/A')}")
                    st.write(f"- Requests/sec: {scale.get('requests_per_second', 'N/A')}")
                    st.write(f"- Data: {scale.get('data_size', 'N/A')}")
                    
                    with st.expander("💡 Key Concepts & Approaches"):
                        st.write("**Key Concepts:**")
                        for concept in problem.get('key_concepts_to_cover', []):
                            st.write(f"- {concept}")
                        
                        st.write("**Common Approaches:**")
                        for approach in problem.get('common_approaches', []):
                            st.write(f"- {approach}")
                
                except Exception as e:
                    st.error(f"Error generating system design problem: {str(e)}")


def show_progress_tracker():
    """Progress tracker page"""
    st.header("Progress Tracker")
    
    st.info("📊 Progress tracking coming soon! This will show your completed challenges, course progress, and skill development over time.")
    
    # Placeholder metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Challenges Completed", "0", "+0")
    with col2:
        st.metric("Hours Practiced", "0", "+0")
    with col3:
        st.metric("Skills Improved", "0", "+0")
    with col4:
        st.metric("Milestones Achieved", "0/0")
    
    st.divider()
    
    st.subheader("Recent Activity")
    st.write("No activity yet. Start practicing to see your progress!")


if __name__ == "__main__":
    main()
