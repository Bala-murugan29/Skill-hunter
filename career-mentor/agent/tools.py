"""
Tools for the Career Mentor Agent
- JD Parser: Extract skills from job descriptions
- Skill Gap Analyzer: Compare student profile with job requirements
- Course Recommender: Find relevant courses
- Challenge Generator: Create practice problems
"""
from typing import List, Dict, Optional, Set
import json
import re
import config
from .openrouter_client import get_client

client = get_client()


class JobDescriptionParser:
    """Parse job descriptions and extract structured information"""
    
    def __init__(self):
        self.client = client
        self.model_name = config.MODEL_NAME
    
    def parse_jd(self, job_description: str) -> Dict[str, any]:
        """
        Extract structured information from a job description
        Returns: skills, experience level, education, responsibilities, nice-to-haves
        """
        prompt = f"""
        Parse this job description and extract structured information.
        
        Job Description:
        {job_description}
        
        Extract and return JSON with:
        {{
            "job_title": str,
            "company": str (if mentioned),
            "required_skills": [
                {{
                    "skill": str,
                    "category": "programming_language|framework|tool|soft_skill|domain_knowledge",
                    "importance": "must_have|preferred"
                }}
            ],
            "experience_level": "entry|junior|mid|senior|lead",
            "education_requirements": [str],
            "responsibilities": [str],
            "nice_to_have": [str],
            "job_type": "full_time|part_time|contract|internship"
        }}
        
        Be thorough in extracting skills. Include:
        - Programming languages
        - Frameworks and libraries
        - Tools and platforms
        - Soft skills (communication, teamwork, etc.)
        - Domain knowledge
        """
        
        try:
            response = self.client.create_chat_completion(
                model=self.model_name,
                max_tokens=2048,
                messages=[{"role": "user", "content": prompt}]
            )
            text = response.choices[0].message.content if response.choices else ""
            
            # Clean JSON from markdown
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            elif "```" in text:
                text = text.split("```")[1].split("```")[0]
            
            parsed_jd = json.loads(text)
            return parsed_jd
            
        except Exception as e:
            print(f"Error parsing JD: {e}")
            # Fallback to keyword extraction
            return self._fallback_parse(job_description)
    
    def _fallback_parse(self, job_description: str) -> Dict:
        """Simple keyword-based fallback parsing"""
        common_skills = [
            "python", "java", "javascript", "react", "node.js", "sql",
            "aws", "docker", "kubernetes", "git", "agile", "rest api",
            "machine learning", "data analysis", "communication", "teamwork"
        ]
        
        jd_lower = job_description.lower()
        found_skills = [
            {"skill": skill, "category": "programming_language", "importance": "must_have"}
            for skill in common_skills
            if skill in jd_lower
        ]
        
        return {
            "job_title": "Not extracted",
            "company": "Not specified",
            "required_skills": found_skills,
            "experience_level": "mid",
            "education_requirements": [],
            "responsibilities": [],
            "nice_to_have": [],
            "job_type": "full_time"
        }


class SkillGapAnalyzer:
    """Analyze gaps between student profile and job requirements"""
    
    def __init__(self):
        self.client = client
        self.model_name = config.MODEL_NAME
    
    def analyze_gap(self, student_profile: Dict, parsed_jd: Dict) -> Dict[str, any]:
        """
        Compare student skills with job requirements
        Returns detailed gap analysis
        """
        prompt = f"""
        Analyze the skill gap between this student profile and job requirements.
        
        Student Profile:
        {json.dumps(student_profile, indent=2)}
        
        Job Requirements:
        {json.dumps(parsed_jd, indent=2)}
        
        Provide detailed analysis as JSON:
        {{
            "matching_skills": [
                {{
                    "skill": str,
                    "proficiency": "beginner|intermediate|advanced",
                    "gap": "none|needs_practice|needs_improvement"
                }}
            ],
            "missing_skills": [
                {{
                    "skill": str,
                    "category": str,
                    "importance": "critical|high|medium|low",
                    "learning_difficulty": "easy|moderate|hard",
                    "estimated_learning_time_hours": int
                }}
            ],
            "strengths": [str],
            "overall_match_score": float (0-1),
            "readiness_level": "ready|almost_ready|needs_preparation|significant_gaps",
            "priority_skills_to_learn": [str],
            "recommendations": [str]
        }}
        
        Be realistic and encouraging. Consider transferable skills.
        """
        
        try:
            response = self.client.create_chat_completion(
                model=self.model_name,
                max_tokens=2048,
                messages=[{"role": "user", "content": prompt}]
            )
            text = response.choices[0].message.content if response.choices else ""
            
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            elif "```" in text:
                text = text.split("```")[1].split("```")[0]
            
            gap_analysis = json.loads(text)
            return gap_analysis
            
        except Exception as e:
            print(f"Error analyzing gap: {e}")
            return self._fallback_analysis(student_profile, parsed_jd)
    
    def _fallback_analysis(self, student_profile: Dict, parsed_jd: Dict) -> Dict:
        """Simple fallback gap analysis"""
        student_skills = set(s.lower() for s in student_profile.get('skills', []))
        required_skills = set(
            s['skill'].lower() for s in parsed_jd.get('required_skills', [])
        )
        
        matching = student_skills.intersection(required_skills)
        missing = required_skills - student_skills
        
        return {
            "matching_skills": [
                {"skill": s, "proficiency": "intermediate", "gap": "needs_practice"}
                for s in matching
            ],
            "missing_skills": [
                {
                    "skill": s,
                    "category": "technical",
                    "importance": "high",
                    "learning_difficulty": "moderate",
                    "estimated_learning_time_hours": 40
                }
                for s in missing
            ],
            "strengths": list(matching),
            "overall_match_score": len(matching) / len(required_skills) if required_skills else 0,
            "readiness_level": "needs_preparation",
            "priority_skills_to_learn": list(missing)[:5],
            "recommendations": ["Focus on missing technical skills", "Build projects to demonstrate abilities"]
        }


class PracticeChallengeGenerator:
    """Generate coding challenges and behavioral interview questions"""
    
    def __init__(self):
        self.client = client
        self.model_name = config.MODEL_NAME
    
    def generate_coding_challenges(self, skills: List[str], 
                                   difficulty: str = "medium",
                                   count: int = 3) -> List[Dict]:
        """Generate coding challenges for specific skills"""
        prompt = f"""
        Generate {count} coding challenges to practice these skills: {', '.join(skills)}
        Difficulty: {difficulty}
        
        For each challenge, provide JSON:
        {{
            "challenges": [
                {{
                    "title": str,
                    "description": str,
                    "difficulty": "{difficulty}",
                    "skills_practiced": [str],
                    "input_format": str,
                    "output_format": str,
                    "example_input": str,
                    "example_output": str,
                    "constraints": [str],
                    "hints": [str],
                    "estimated_time_minutes": int,
                    "learning_objectives": [str]
                }}
            ]
        }}
        
        Make challenges practical and relevant to real-world scenarios.
        Include clear problem statements and examples.
        """
        
        try:
            response = self.client.create_chat_completion(
                model=self.model_name,
                max_tokens=2048,
                messages=[{"role": "user", "content": prompt}]
            )
            text = response.choices[0].message.content if response.choices else ""
            
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            elif "```" in text:
                text = text.split("```")[1].split("```")[0]
            
            result = json.loads(text)
            return result.get('challenges', [])
            
        except Exception as e:
            print(f"Error generating challenges: {e}")
            return []
    
    def generate_behavioral_questions(self, job_role: str, 
                                     count: int = 5) -> List[Dict]:
        """Generate behavioral interview questions for a role"""
        prompt = f"""
        Generate {count} behavioral interview questions for a {job_role} position.
        
        Return JSON:
        {{
            "questions": [
                {{
                    "question": str,
                    "category": "leadership|teamwork|problem_solving|conflict_resolution|communication",
                    "what_to_assess": str,
                    "star_framework_guide": {{
                        "situation": str,
                        "task": str,
                        "action": str,
                        "result": str
                    }},
                    "sample_answer_structure": str,
                    "common_mistakes": [str]
                }}
            ]
        }}
        
        Focus on questions commonly asked in tech interviews.
        """
        
        try:
            response = self.model.generate_content(prompt)
            text = response.text.strip()
            
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            elif "```" in text:
                text = text.split("```")[1].split("```")[0]
            
            result = json.loads(text)
            return result.get('questions', [])
            
        except Exception as e:
            print(f"Error generating behavioral questions: {e}")
            return []
    
    def generate_system_design_prompt(self, skill_level: str) -> Dict:
        """Generate a system design interview prompt"""
        prompt = f"""
        Generate a system design interview question appropriate for {skill_level} level.
        
        Return JSON:
        {{
            "problem_statement": str,
            "requirements": {{
                "functional": [str],
                "non_functional": [str]
            }},
            "scale_parameters": {{
                "users": str,
                "requests_per_second": str,
                "data_size": str
            }},
            "evaluation_criteria": [str],
            "key_concepts_to_cover": [str],
            "common_approaches": [str],
            "follow_up_questions": [str]
        }}
        """
        
        try:
            response = self.model.generate_content(prompt)
            text = response.text.strip()
            
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            elif "```" in text:
                text = text.split("```")[1].split("```")[0]
            
            return json.loads(text)
            
        except Exception as e:
            print(f"Error generating system design prompt: {e}")
            return {}


class ResumeParser:
    """Extract skills and information from resume documents"""
    
    def __init__(self):
        self.client = client
        self.model_name = config.MODEL_NAME
    
    def extract_text_from_pdf(self, pdf_file) -> str:
        """Extract text content from PDF file"""
        try:
            from PyPDF2 import PdfReader
            pdf_reader = PdfReader(pdf_file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text()
            return text
        except Exception as e:
            print(f"Error extracting text from PDF: {e}")
            return ""
    
    def extract_text_from_docx(self, docx_file) -> str:
        """Extract text content from DOCX file"""
        try:
            from docx import Document
            doc = Document(docx_file)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            print(f"Error extracting text from DOCX: {e}")
            return ""
    
    def parse_resume(self, resume_text: str) -> Dict[str, any]:
        """
        Parse resume text and extract structured information
        Returns: name, email, phone, skills, experience, education
        """
        prompt = f"""
        Parse this resume and extract structured information.
        
        Resume Text:
        {resume_text}
        
        Extract and return JSON with:
        {{
            "name": str,
            "email": str (if found),
            "phone": str (if found),
            "summary": str (professional summary if available),
            "skills": [str] (all technical and soft skills mentioned),
            "skills_categories": {{
                "programming_languages": [str],
                "frameworks_libraries": [str],
                "tools_platforms": [str],
                "soft_skills": [str],
                "domain_expertise": [str]
            }},
            "experience": [
                {{
                    "job_title": str,
                    "company": str,
                    "duration": str,
                    "description": str,
                    "key_accomplishments": [str]
                }}
            ],
            "education": [
                {{
                    "degree": str,
                    "field": str,
                    "institution": str,
                    "graduation_year": str
                }}
            ],
            "certifications": [str] (if any),
            "experience_level": "entry|junior|mid|senior|lead",
            "years_of_experience": float,
            "key_strengths": [str]
        }}
        
        Be thorough in extracting all skills mentioned in the resume.
        Categorize skills appropriately.
        Calculate years of experience from dates if available.
        """
        
        try:
            response = self.client.create_chat_completion(
                model=self.model_name,
                max_tokens=2048,
                messages=[{"role": "user", "content": prompt}]
            )
            text = response.choices[0].message.content if response.choices else ""
            
            # Clean JSON from markdown
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            elif "```" in text:
                text = text.split("```")[1].split("```")[0]
            
            parsed_resume = json.loads(text)
            return parsed_resume
            
        except Exception as e:
            print(f"Error parsing resume: {e}")
            return self._fallback_parse(resume_text)
    
    def _fallback_parse(self, resume_text: str) -> Dict:
        """Simple fallback resume parsing"""
        # Extract basic information using keyword matching
        import re
        
        # Try to extract name - usually the first line or near the top
        lines = resume_text.strip().split('\n')
        name = ""
        
        # Filter empty lines and get the first non-empty line as potential name
        non_empty_lines = [line.strip() for line in lines if line.strip()]
        
        if non_empty_lines:
            # First line is often the name
            potential_name = non_empty_lines[0]
            # Check if it looks like a name (not an email, phone, or URL)
            if not any(char in potential_name for char in ['@', 'http', 'www', '(', ')', '+']) and len(potential_name) < 100:
                name = potential_name
            else:
                # Try to find a name pattern: Capital Letter Capital Letter
                for line in non_empty_lines[:10]:
                    # Check for pattern like "John Doe" or similar
                    if re.match(r'^[A-Z][a-z]+ [A-Z][a-z]+', line):
                        name = line
                        break
        
        # Try to extract email
        email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', resume_text)
        email = email_match.group(0) if email_match else ""
        
        # Try to extract phone
        phone_match = re.search(r'\+?[\d\s\-\(\)]{10,}', resume_text)
        phone = phone_match.group(0) if phone_match else ""
        
        # Try to extract summary from common header patterns
        summary = ""
        summary_patterns = ['summary', 'objective', 'professional summary', 'about']
        for pattern in summary_patterns:
            if pattern.lower() in resume_text.lower():
                # Find the position and extract a few lines after it
                idx = resume_text.lower().find(pattern.lower())
                after_pattern = resume_text[idx + len(pattern):idx + 300]
                lines_after = [l.strip() for l in after_pattern.split('\n') if l.strip()]
                if lines_after:
                    summary = lines_after[0][:200]
                break
        
        # Common skills to look for
        common_skills = [
            "python", "java", "javascript", "typescript", "c++", "c#", "ruby", "php", "swift", "kotlin",
            "react", "angular", "vue", "node.js", "django", "flask", "spring", "fastapi",
            "sql", "mongodb", "postgresql", "mysql", "redis", "cassandra",
            "aws", "azure", "gcp", "docker", "kubernetes", "jenkins", "git",
            "machine learning", "deep learning", "nlp", "computer vision", "data analysis", "data science",
            "communication", "leadership", "teamwork", "problem solving", "analytical", "creative"
        ]
        
        resume_lower = resume_text.lower()
        found_skills = [skill for skill in common_skills if skill in resume_lower]
        
        return {
            "name": name if name else "Resume Candidate",
            "email": email,
            "phone": phone,
            "summary": summary,
            "skills": found_skills,
            "skills_categories": {
                "programming_languages": [s for s in found_skills if s in ["python", "java", "javascript", "typescript", "c++", "c#", "ruby", "php"]],
                "frameworks_libraries": [s for s in found_skills if s in ["react", "angular", "vue", "node.js", "django", "flask"]],
                "tools_platforms": [s for s in found_skills if s in ["docker", "kubernetes", "aws", "azure", "gcp"]],
                "soft_skills": [s for s in found_skills if s in ["communication", "leadership", "teamwork"]],
                "domain_expertise": []
            },
            "experience": [],
            "education": [],
            "certifications": [],
            "experience_level": "mid",
            "years_of_experience": 0,
            "key_strengths": found_skills[:5]
        }
