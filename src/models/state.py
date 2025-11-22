from typing import TypedDict, List, Dict, Any

class AgentState(TypedDict):
    # Input
    pdf_text: str
    profile_data: Dict[str, Any] # Structured data from Extractor
    
    # Agent Outputs
    recruiter_score: Dict[str, Any]
    improved_content: Dict[str, Any] # About, Experience, Headline
    skill_gap_analysis: Dict[str, Any]
    strategic_plan: str
    
    # Metadata
    current_step: str
    errors: List[str]
