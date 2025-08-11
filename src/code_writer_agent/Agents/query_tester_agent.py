from typing import Dict
from Agents.state import SupervisorState
from langchain_core.messages import AIMessage, HumanMessage
from langgraph.graph import END
from LLM.langchain_ollama_model import llm

# Test user query is for code writing or any other task.
def query_tester(state: SupervisorState) -> Dict:
    """Flag the task if it is not related to code writing."""
    
    task = state.get('messages', "No messages yet.")[0].content.strip()
    # Create research prompt
    testing_prompt = f"""You are a query tester agent. Your task is to provide response in "Yes" or "No".
    Response only with "Yes":
        if the task is related to code writing.
    Respond with "No, <Ask to stay on coding topic>":
        if the task is not related to code writing.
        If task is related to provide any information.
        Greetings, salutations, or any other non-code related task.
        
    Don't entertain any other task apart of coding.
    Task: {task}"""
    
    # Get research from LLM
    test_response = llm.invoke([HumanMessage(content=testing_prompt)])
    test_status = test_response.content
    
    if "yes" in test_status.lower():
        agent_message = "Task is related to code writing. Proceeding with the task."
        next_agent = "supervisor"
        query_tester_status = True
    else:
        agent_message = "Task is not related to code writing. No further action needed."
        next_agent = END
        query_tester_status = False
    print(f"Query Tester Agent: {agent_message}")
    return {
        "messages": [AIMessage(content=agent_message)],
        "next_agent": next_agent,
        "query_tester_status" : query_tester_status
        
    }
