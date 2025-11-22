from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

def strategist_agent(state):
    print("--- Agent: Strategy Advisor ---")
    profile = state["profile_data"]
    score = state.get("recruiter_score", {}).get("score", 50)
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)
    
    prompt = f"""
    You are a Career Strategist. Create a roadmap for this user.
    
    Current Score: {score}/100
    Profile Summary: {profile.get('headline')}
    
    Task:
    Create a "30-60-90 Day Plan" to upgrade their career.
    - Phase 1 (Day 1-30): Profile & Brand Fixes.
    - Phase 2 (Day 31-60): Networking & Content.
    - Phase 3 (Day 61-90): Job Application & Interview Prep.
    
    Output as clean Markdown.
    """
    
    response = llm.invoke([HumanMessage(content=prompt)])
    return {"strategic_plan": response.content}
