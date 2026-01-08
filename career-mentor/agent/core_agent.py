"""
Core Career Mentor Agent using OpenRouter API (no openai dependency)
"""
from typing import Dict, List, Optional, Any
import json
from datetime import datetime
import config
from .openrouter_client import get_client

client = get_client()


class CareerMentorAgent:
    """
    Main agentic system for career mentoring with:
    - Tool use (JD parsing, course retrieval, challenge generation)
    - Long-horizon planning
    - Memory and reflection
    """
    
    def __init__(self):
        self.client = client
        self.model_name = config.MODEL_NAME
        self.temperature = config.TEMPERATURE
        self.max_tokens = config.MAX_OUTPUT_TOKENS
        self.memory: List[Dict[str, Any]] = []
        self.planning_state = {}
        
    def add_to_memory(self, interaction_type: str, data: Dict[str, Any]):
        """Store interaction in agent memory for context"""
        self.memory.append({
            "timestamp": datetime.now().isoformat(),
            "type": interaction_type,
            "data": data
        })
        
        # Keep memory manageable (last 50 interactions)
        if len(self.memory) > 50:
            self.memory = self.memory[-50:]
    
    def get_relevant_memory(self, query: str, limit: int = 5) -> List[Dict]:
        """Retrieve relevant past interactions"""
        # Simple recency-based retrieval (can be enhanced with embedding similarity)
        return self.memory[-limit:] if self.memory else []
    
    def reflect_on_progress(self, student_id: str, progress_data: Dict) -> Dict[str, Any]:
        """
        Reflection mechanism: Analyze student progress and adapt recommendations
        """
        reflection_prompt = f"""
        As a career mentor AI, reflect on this student's progress:
        
        Progress Data:
        {json.dumps(progress_data, indent=2)}
        
        Recent Memory:
        {json.dumps(self.get_relevant_memory("progress"), indent=2)}
        
        Provide a reflection with:
        1. Achievements and strengths
        2. Areas needing improvement
        3. Recommended adjustments to the learning plan
        4. Motivational insights
        5. Next immediate actions
        
        Format as JSON with keys: achievements, improvements, adjustments, motivation, next_actions
        """
        
        response = self.client.create_chat_completion(
            model=self.model_name,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{"role": "user", "content": reflection_prompt}]
        )

        try:
            text = response.choices[0].message.content if response.choices else ""
            reflection = json.loads((text or "").strip().replace("```json", "").replace("```", ""))
        except:
            reflection = {
                "achievements": ["Progress recorded"],
                "improvements": ["Continue consistent learning"],
                "adjustments": ["No major changes needed"],
                "motivation": "Keep up the great work!",
                "next_actions": ["Complete next milestone"]
            }
        
        client = OpenAI(
            api_key=config.OPENROUTER_API_KEY,
            base_url=config.OPENROUTER_BASE_URL
        )
        return reflection
    
    def plan_learning_path(
        self, 
        skill_gaps: List[str], 
        student_profile: Dict,
        target_timeline_weeks: int = 12
    ) -> Dict[str, Any]:
        """
        Long-horizon planning: Create multi-step learning roadmap
        """
        planning_prompt = f"""
        You are an expert career mentor. Create a detailed, realistic learning roadmap.
        
        Student Profile:
        - Current Skills: {student_profile.get('skills', [])}
        - Education: {student_profile.get('education', 'Not specified')}
        - Experience: {student_profile.get('experience', 'Entry level')}
        - Available Hours/Week: {student_profile.get('hours_per_week', 10)}
        
        Skill Gaps to Address:
        {json.dumps(skill_gaps, indent=2)}
        
        Target Timeline: {target_timeline_weeks} weeks
        
        Create a roadmap with:
        1. Phases (divide timeline into logical phases)
        2. For each phase:
           - Duration (in weeks)
           - Focus skills
           - Specific learning resources (courses, tutorials, projects)
           - Milestones and deliverables
           - Practice requirements
        3. Overall success metrics
        4. Feasibility assessment
        
        IMPORTANT: 
        - Be realistic about time requirements
        - Prioritize skills by importance and learnability
        - Include hands-on projects
        - Suggest specific, real courses/resources
        - Cite sources when possible
        
        Return as JSON with structure:
        {{
            "total_weeks": int,
            "phases": [
                {{
                    "phase_number": int,
                    "phase_name": str,
                    "duration_weeks": int,
                    "focus_skills": [str],
                    "resources": [
                        {{
                            "type": "course|project|tutorial|book",
                            "name": str,
                            "source": str,
                            "estimated_hours": int,
                            "url": str (if available)
                        }}
                    ],
                    "milestones": [str],
                    "practice_requirements": [str]
                }}
            ],
            "success_metrics": [str],
            "feasibility_score": float (0-1),
            "notes": str
        }}
        """
        
        response = self.client.create_chat_completion(
            model=self.model_name,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{"role": "user", "content": planning_prompt}]
        )

        try:
            # Extract JSON from response
            text = response.choices[0].message.content if response.choices else ""
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            elif "```" in text:
                text = text.split("```")[1].split("```")[0]
            
            roadmap = json.loads(text)
        except Exception as e:
            print(f"Error parsing roadmap: {e}")
            # Fallback roadmap
            roadmap = {
                "total_weeks": target_timeline_weeks,
                "phases": [
                    {
                        "phase_number": 1,
                        "phase_name": "Foundation Building",
                        "duration_weeks": target_timeline_weeks // 2,
                        "focus_skills": skill_gaps[:len(skill_gaps)//2],
                        "resources": [],
                        "milestones": ["Complete foundational learning"],
                        "practice_requirements": ["Daily practice"]
                    },
                    {
                        "phase_number": 2,
                        "phase_name": "Advanced Application",
                        "duration_weeks": target_timeline_weeks - (target_timeline_weeks // 2),
                        "focus_skills": skill_gaps[len(skill_gaps)//2:],
                        "resources": [],
                        "milestones": ["Build portfolio projects"],
                        "practice_requirements": ["Weekly projects"]
                    }
                ],
                "success_metrics": ["Skill proficiency", "Project completion"],
                "feasibility_score": 0.7,
                "notes": "Customize based on your pace"
            }
        
        self.add_to_memory("planning", {
            "skill_gaps": skill_gaps,
            "timeline": target_timeline_weeks,
            "roadmap": roadmap
        })
        
        return roadmap
    
    def generate_system_prompt(self) -> str:
        """Generate dynamic system prompt with memory context"""
        recent_memory = self.get_relevant_memory("context", limit=3)
        
        prompt = f"""
        You are a Career Readiness Mentor AI with expertise in:
        - Software engineering career paths
        - Skill assessment and gap analysis
        - Educational resource curation
        - Personalized learning path creation
        - Interview preparation
        - Technical skill development
        
        Your capabilities:
        - Parse job descriptions and extract requirements
        - Analyze student profiles and identify skill gaps
        - Create realistic, achievable learning roadmaps
        - Generate practice challenges and interview questions
        - Track progress and provide adaptive feedback
        - Maintain memory of student interactions
        
        Guidelines:
        - Always be encouraging and supportive
        - Provide specific, actionable advice
        - Cite sources for courses and resources
        - Be realistic about time commitments
        - Never hallucinate credentials or certifications
        - Respect privacy and handle PII carefully
        - Ensure all recommendations are safe and appropriate
        
        Recent Context:
        {json.dumps(recent_memory, indent=2) if recent_memory else "No recent context"}
        """
        
        return prompt
