from langchain.prompts import ChatPromptTemplate
from typing import  Dict
from Agents.state import SupervisorState
from langchain_core.messages import AIMessage
from langgraph.graph import END
from LLM.langchain_ollama_model import llm


def supervisor_agent(state : SupervisorState) -> Dict:
    """supervior decide which agent to call next

    Args:
        state (SupervisorState): current state of the supervisor
    """
    messages = state.get('messages', "No messages yet.")[0].content.strip()
    td_data = bool(state.get('td_data', ''))
    status = bool(state.get('status', False))
    code = bool(state.get('code', ''))
    query_tester_status = bool(state.get('query_tester_status', ''))

    if query_tester_status == True:
        if td_data == True and code == True and status == True:
            supervisor_msg = "Task is complete. No further action needed."
            next_agent = END
        elif (status is False and td_data is True and code is False):
            supervisor_msg = "Calling coding agent to write the code based on the technical document."
            next_agent = 'coding_agent'
        elif state is False and td_data is False:
            supervisor_msg = "Calling technical document writer agent to write the technical document."
            next_agent = 'technical_document_writer_agent'
        elif td_data is False and code is False:
            next_agent = 'technical_document_writer_agent'
            supervisor_msg = "No technical document found. Calling technical document writer agent to write the technical document."
        else:
            supervisor_msg = "No action needed. Waiting for the next task."
            next_agent = END
    else:
        supervisor_msg = "Task is not related to code writing. No further action needed."
        next_agent = END
    
    print(f"Supervisor Agent: {supervisor_msg}")
    return{
        "messages" : [AIMessage(content=supervisor_msg)],
        "next_agent": next_agent,
        "task": messages
    }
