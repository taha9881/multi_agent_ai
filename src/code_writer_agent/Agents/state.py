from langgraph.graph import MessagesState

class SupervisorState(MessagesState):
    """State for the multi-agent system"""
    next_agent: str = ""
    td_data: str = ""
    status: bool = False
    task: str = ""
    code: str = ""
    query_tester_status: bool = None
