from langgraph.graph import StateGraph, END
from src.models.state import AgentState
from src.agents.extractor import extractor_agent
from src.agents.recruiter import recruiter_agent
from src.agents.writer import writer_agent
from src.agents.skill_gap import skill_gap_agent
from src.agents.strategist import strategist_agent

def build_pipeline():
    workflow = StateGraph(AgentState)
    
    # Add Nodes
    workflow.add_node("extractor", extractor_agent)
    workflow.add_node("recruiter", recruiter_agent)
    workflow.add_node("writer", writer_agent)
    workflow.add_node("skill_gap", skill_gap_agent)
    workflow.add_node("strategist", strategist_agent)
    
    # Define Edges (Sequential Flow)
    workflow.set_entry_point("extractor")
    workflow.add_edge("extractor", "recruiter")
    workflow.add_edge("recruiter", "writer")
    workflow.add_edge("writer", "skill_gap")
    workflow.add_edge("skill_gap", "strategist")
    workflow.add_edge("strategist", END)
    
    return workflow.compile()
