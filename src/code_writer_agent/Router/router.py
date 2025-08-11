from typing import Literal
from Agents.state import SupervisorState
from langgraph.graph import END

def router(state: SupervisorState) -> Literal["supervisor", "end"]:
    """Route based on query_tester_status in state"""
    if state.get("query_tester_status") is None:
        return "supervisor"
    elif state.get("query_tester_status") == True:
        return "supervisor"
    else:
        return "end"