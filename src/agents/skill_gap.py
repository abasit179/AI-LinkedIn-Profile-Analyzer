from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
import json

def skill_gap_agent(state):
    print("--- Agent: Skill Gap Analyzer ---")
    profile = state["profile_data"]
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.5)
    
    prompt = f"""
    You are a Career Coach. Analyze the skills gap for this user.
    
    PROFILE SKILLS: {profile.get('skills', [])}
    HEADLINE/ROLE: {profile.get('headline', 'Unknown')}
    
    Task:
    1. Identify their likely Target Role based on the headline/experience.
    2. List "Missing Hard Skills" for that role in the current market.
    3. List "Missing Soft Skills".
    4. Recommend 3 specific certifications or courses.
    
    Return JSON:
    {{
        "target_role": "string",
        "missing_hard_skills": ["string"],
        "missing_soft_skills": ["string"],
        "recommended_learning": ["string"]
    }}
    """
    
    try:
        response = llm.invoke([HumanMessage(content=prompt)])
        content = response.content.replace("```json", "").replace("```", "").strip()
        data = json.loads(content)
        return {"skill_gap_analysis": data}
    except Exception as e:
        return {"errors": [f"Skill Gap Error: {str(e)}"]}
