from typing import Dict
from Agents.state import SupervisorState
from langchain_core.messages import AIMessage, HumanMessage
from langgraph.graph import END
from LLM.langchain_ollama_model import llm

# Coding Agent Function
def coding_agent(state: SupervisorState) -> Dict:
    """Coding Agent which should take the task from the state and write a code."""
    
    td_data = state.get("td_data", "No Requirement Passed. No code required.")
    
    # Create coding prompt
    td_prompt = f"""You are a exprienced python coding agent, your task is to write a code for the following task:
    Don't include any comments in the code, just write the code.
    Don't include any additional information, just write the code.
    {td_data}"""
    
    # Get research from LLM
    response = llm.invoke([HumanMessage(content=td_prompt)])
    code = response.content

    print(f"Code generated:\n {code}")
    
    return {
        "messages": [AIMessage(content=f"💻 Coding Agent: I've completed the code for the task.\n\nCode:\n{code[:100]}...")],
        "code": code,
        "next_agent": "supervisor",
        "status": True 
    }
