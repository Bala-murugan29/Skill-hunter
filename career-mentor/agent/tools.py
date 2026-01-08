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
