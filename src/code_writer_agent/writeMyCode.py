# import necessary libraries
from Agents.state import SupervisorState
from langgraph.graph import StateGraph, END
from Router.router import router
from Agents.supervisor_agent import supervisor_agent
from Agents.td_writer import td_writer_agent
from Agents.coding_agent import coding_agent
from Agents.query_tester_agent import query_tester
from dotenv import load_dotenv
from PPrint.pretty_print import pretty_print_messages

load_dotenv()

# Create workflow
workflow = StateGraph(SupervisorState)

# Add nodes
workflow.add_node("supervisor", supervisor_agent)
workflow.add_node("technical_document_writer_agent", td_writer_agent)
workflow.add_node("coding_agent", coding_agent)
workflow.add_node("query_tester_agent", query_tester)

# Set entry point
workflow.set_entry_point("query_tester_agent")

# Add conditional edges from query_tester_agent
workflow.add_conditional_edges(
    "query_tester_agent",
    router,
    {
        "supervisor": "supervisor",
        "end": END
    }
)

# Add sequential edges for the main processing path
workflow.add_edge("supervisor", "technical_document_writer_agent")
workflow.add_edge("technical_document_writer_agent", "coding_agent")
workflow.add_edge("coding_agent", END)

graph=workflow.compile()
# Run the multi-agent graph
def run_chatbot():
    """Run the multi-agent chatbot in command line"""
    print("🤖 Multi-Agent Chatbot Started!")
    print("Type 'quit', 'exit', or 'q' to stop the chatbot.")
    print("=" * 60)
    
    while True:
        try:
            # Get user input
            user_input = input("\n👤 You: ").strip()
            
            # Check for exit commands
            if user_input.lower() in ['quit', 'exit', 'q', '']:
                print("\n👋 Goodbye! Thanks for chatting!")
                break
            
            # Prepare the message for the workflow
            initial_state = {
                "messages": [
                    {
                        "role": "user",
                        "content": user_input
                    }
                ]
            }
            
            print("\n🔄 Processing your request through the multi-agent workflow...")
            print("=" * 60)
            
            # Stream through the workflow
            for chunk in graph.stream(initial_state, subgraphs=True):
                pretty_print_messages(chunk)
            
        except KeyboardInterrupt:
            print("\n\n👋 Chatbot interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error occurred: {e}")
            print("Please try again or type 'quit' to exit.")

# Run the chatbot
if __name__ == "__main__":
    run_chatbot()