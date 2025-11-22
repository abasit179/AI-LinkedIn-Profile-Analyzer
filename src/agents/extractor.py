from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
import json

def extractor_agent(state):
    print("--- Agent: Profile Extractor ---")
    pdf_text = state["pdf_text"][:20000] # Truncate for safety
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    
    prompt = f"""
    You are an expert Data Extractor. Extract structured data from this LinkedIn Profile PDF text.
    
    TEXT:
    {pdf_text}
    
    Return JSON with keys:
    - name (string)
    - headline (string)
    - email (string)
    - about (string)
    - experience (list of dicts: title, company, dates, description)
    - education (list of dicts: school, degree, dates)
    - skills (list of strings)
    - certifications (list of strings)
    
    Ensure the JSON is valid.
    """
    
    try:
        response = llm.invoke([HumanMessage(content=prompt)])
        # Basic cleanup to find JSON
        content = response.content
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0]
        elif "```" in content:
            content = content.split("```")[1].split("```")[0]
            
        data = json.loads(content.strip())
        return {"profile_data": data}
    except Exception as e:
        return {"errors": [f"Extractor Error: {str(e)}"]}
