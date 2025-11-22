from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
import json

def recruiter_agent(state):
    print("--- Agent: Recruiter Scorer ---")
    profile = state["profile_data"]
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.5)
    
    prompt = f"""
    You are a Senior Technical Recruiter. Evaluate this profile.
    
    PROFILE:
    {json.dumps(profile, indent=2)}
    
    Task:
    1. Score (0-100) based on Clarity, Impact, and Completeness.
    2. Identify "Red Flags" (e.g., gaps, vague descriptions).
    3. Identify "Green Flags" (e.g., metrics, clear progression).
    4. Estimate "ATS Compatibility" (Low/Medium/High).
    
    Return JSON:
    {{
        "score": int,
        "ats_compatibility": "string",
        "summary": "string",
        "red_flags": ["string"],
        "green_flags": ["string"]
    }}
    """
    
    try:
        response = llm.invoke([HumanMessage(content=prompt)])
        content = response.content.replace("```json", "").replace("```", "").strip()
        data = json.loads(content)
        return {"recruiter_score": data}
    except Exception as e:
        return {"errors": [f"Recruiter Error: {str(e)}"]}
