"""
RAG (Retrieval-Augmented Generation) System for Career Mentor
Uses ChromaDB for vector storage with sentence-transformers embeddings
"""
try:
    import chromadb
    from chromadb.config import Settings
    CHROMADB_AVAILABLE = True
except Exception as e:
    CHROMADB_AVAILABLE = False
    print(f"Warning: ChromaDB not available ({e}). RAG features will be limited.")

from typing import List, Dict, Optional
import config
import os

# Try to use sentence-transformers for embeddings (no API key needed)
try:
    from sentence_transformers import SentenceTransformer
    EMBEDDING_MODEL = SentenceTransformer('tngtech/deepseek-r1t2-chimera:free ')
    EMBEDDING_AVAILABLE = True
except:
    EMBEDDING_AVAILABLE = False
    EMBEDDING_MODEL = None


class RAGSystem:
    """
    RAG system for retrieving relevant:
    - Job descriptions
    - Course content
    - Coding challenges
    """
    
    def __init__(self):
        # Initialize ChromaDB if available
        self.client = None
        self.jobs_collection = None
        self.courses_collection = None
        self.challenges_collection = None
        
        if CHROMADB_AVAILABLE:
            try:
                os.makedirs(config.CHROMA_PERSIST_DIRECTORY, exist_ok=True)
                
                self.client = chromadb.PersistentClient(
                    path=config.CHROMA_PERSIST_DIRECTORY
                )
                
                # Create collections for different content types
                self.jobs_collection = self.client.get_or_create_collection(
                    name=config.COLLECTION_JOBS,
                    metadata={"description": "Job descriptions and requirements"}
                )
                
                self.courses_collection = self.client.get_or_create_collection(
                    name=config.COLLECTION_COURSES,
                    metadata={"description": "Course catalog and learning resources"}
                )
                
                self.challenges_collection = self.client.get_or_create_collection(
                    name=config.COLLECTION_CHALLENGES,
                    metadata={"description": "Coding challenges and practice problems"}
                )
            except Exception as e:
                print(f"Warning: Failed to initialize ChromaDB: {e}")
                self.client = None
    
    def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding using sentence-transformers"""
        if not EMBEDDING_AVAILABLE:
            print("Warning: Embeddings not available, using zero vector")
            return [0.0] * 384
        try:
            embedding = EMBEDDING_MODEL.encode(text).tolist()
            return embedding
        except Exception as e:
            print(f"Error generating embedding: {e}")
            # Return zero vector as fallback
            return [0.0] * 384
    
    def add_job_description(self, job_id: str, title: str, company: str, 
                           description: str, requirements: List[str], 
                           metadata: Optional[Dict] = None):
        """Add a job description to the vector store"""
        if not self.jobs_collection:
            print("Warning: ChromaDB not available, skipping job addition")
            return
            
        combined_text = f"{title} at {company}\n{description}\nRequirements: {', '.join(requirements)}"
        
        full_metadata = {
            "title": title,
            "company": company,
            "requirements": requirements,
            **(metadata or {})
        }
        
        self.jobs_collection.add(
            ids=[job_id],
            documents=[combined_text],
            metadatas=[full_metadata]
        )
    
    def add_course(self, course_id: str, title: str, provider: str,
                   description: str, skills: List[str], 
                   duration_hours: int, level: str,
                   url: Optional[str] = None):
        """Add a course to the vector store"""
        if not self.courses_collection:
            print("Warning: ChromaDB not available, skipping course addition")
            return
            
        combined_text = f"{title} by {provider}\n{description}\nSkills: {', '.join(skills)}"
        
        metadata = {
            "title": title,
            "provider": provider,
            "skills": skills,
            "duration_hours": duration_hours,
            "level": level,
            "url": url or ""
        }
        
        self.courses_collection.add(
            ids=[course_id],
            documents=[combined_text],
            metadatas=[metadata]
        )
    
    def add_coding_challenge(self, challenge_id: str, title: str,
                           description: str, difficulty: str,
                           skills: List[str], topic: str,
                           solution_notes: Optional[str] = None):
        """Add a coding challenge to the vector store"""
        if not self.challenges_collection:
            print("Warning: ChromaDB not available, skipping challenge addition")
            return
        combined_text = f"{title}\n{description}\nTopic: {topic}\nSkills: {', '.join(skills)}"
        
        metadata = {
            "title": title,
            "difficulty": difficulty,
            "skills": skills,
            "topic": topic,
            "solution_notes": solution_notes or ""
        }
        
        self.challenges_collection.add(
            ids=[challenge_id],
            documents=[combined_text],
            metadatas=[metadata]
        )
    
    def search_similar_jobs(self, query: str, n_results: int = 5) -> List[Dict]:
        """Search for similar job descriptions"""
        if not self.jobs_collection:
            print("Warning: ChromaDB not available, returning empty results")
            return []
            
        try:
            results = self.jobs_collection.query(
                query_texts=[query],
                n_results=min(n_results, self.jobs_collection.count())
            )
            
            return self._format_results(results)
        except Exception as e:
            print(f"Error searching jobs: {e}")
            return []
    
    def search_courses(self, skills: List[str], level: Optional[str] = None,
                      n_results: int = 10) -> List[Dict]:
        """Search for relevant courses based on skills"""
        if not self.courses_collection:
            print("Warning: ChromaDB not available, returning empty results")
            return []
            
        query = f"Learn {', '.join(skills)}"
        
        try:
            where_filter = {"level": level} if level else None
            
            results = self.courses_collection.query(
                query_texts=[query],
                n_results=min(n_results, self.courses_collection.count()),
                where=where_filter if where_filter else None
            )
            
            return self._format_results(results)
        except Exception as e:
            print(f"Error searching courses: {e}")
            return []
    
    def search_challenges(self, skills: List[str], difficulty: Optional[str] = None,
                         n_results: int = 10) -> List[Dict]:
        """Search for coding challenges based on skills"""
        if not self.challenges_collection:
            print("Warning: ChromaDB not available, returning empty results")
            return []
            
        query = f"Practice {', '.join(skills)}"
        
        try:
            where_filter = {"difficulty": difficulty} if difficulty else None
            
            results = self.challenges_collection.query(
                query_texts=[query],
                n_results=min(n_results, self.challenges_collection.count()),
                where=where_filter if where_filter else None
            )
            
            return self._format_results(results)
        except Exception as e:
            print(f"Error searching challenges: {e}")
            return []
    
    def _format_results(self, results: Dict) -> List[Dict]:
        """Format ChromaDB results into usable dictionaries"""
        if not results or not results.get('ids'):
            return []
        
        formatted = []
        for i in range(len(results['ids'][0])):
            formatted.append({
                'id': results['ids'][0][i],
                'document': results['documents'][0][i],
                'metadata': results['metadatas'][0][i],
                'distance': results['distances'][0][i] if 'distances' in results else None
            })
        
        return formatted
    
    def get_collection_stats(self) -> Dict[str, int]:
        """Get statistics about the vector store"""
        return {
            "jobs": self.jobs_collection.count() if self.jobs_collection else 0,
            "courses": self.courses_collection.count() if self.courses_collection else 0,
            "challenges": self.challenges_collection.count() if self.challenges_collection else 0
        }
