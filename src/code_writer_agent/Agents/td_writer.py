from typing import Dict
from Agents.state import SupervisorState
from langchain_core.messages import AIMessage, HumanMessage
from langgraph.graph import END
from LLM.langchain_ollama_model import llm

# Technical Document Writer Agent
def td_writer_agent(state: SupervisorState) -> Dict:
    """Write a technical document based on the user query."""
    
    task = state.get("task", "No Task provided.")
    
    # Create research prompt
    td_prompt = f"""You are a technical requirement writer agent for python based program, you need to write a TD for given task. Were you have to properly analyze the user requirement and write a technical document.
    The technical documentation must include the following sections:
    1. Requirements
    2. Approch to solve the problem in simple steps
    3. Approch should follow the OOPs principles to solve the problem
    4. Approch to perform unit testing on the solution (if applicable)
    5. Don't include any code in the TD, just write the requirements and approach to solve the problem.
    
    Task: {task}"""
    
    # Get research from LLM
    td_response = llm.invoke([HumanMessage(content=td_prompt)])
    td_data = td_response.content
    
    # Create agent message
    agent_message = f"🔍 TD Writer: I've completed the TD on '{task}'.\nRequirements:\n{td_data}"
    
    print(f"TD Writer Agent: {agent_message}")
    return {
        "messages": [AIMessage(content=agent_message)],
        "td_data": td_data,
        "next_agent": "supervisor",
        "status": False 
    }
