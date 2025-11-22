from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
import json

def writer_agent(state):
    print("--- Agent: Writing Improver ---")
    profile = state["profile_data"]
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)
    
    prompt = f"""
    You are a Professional Resume Writer. Rewrite these sections for maximum impact.
    
    PROFILE:
    {json.dumps(profile, indent=2)}
    
    Task:
    1. **Headline**: Create 3 options (Professional, Creative, SEO-Optimized).
    2. **About**: Rewrite as a compelling 1st-person narrative (max 200 words).
    3. **Experience**: Rewrite the most recent role's bullets using the STAR method (Situation, Task, Action, Result).
    
    Return JSON:
    {{
        "headline_options": ["string"],
        "rewritten_about": "string",
        "rewritten_experience": "string (markdown)"
    }}
    """
    
    try:
        response = llm.invoke([HumanMessage(content=prompt)])
        content = response.content.replace("```json", "").replace("```", "").strip()
        data = json.loads(content)
        return {"improved_content": data}
    except Exception as e:
        return {"errors": [f"Writer Error: {str(e)}"]}
