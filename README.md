# Multi-Agent AI Code Writing Assistant

This project is a multi-agent AI system designed to assist with code writing tasks. It leverages multiple specialized agents, orchestrated using [langgraph](https://github.com/langchain-ai/langgraph), to analyze user queries, generate technical documentation, and write Python code based on requirements.

## Features

- **Query Classification:** Determines if a user query is related to code writing.
- **Technical Document Generation:** Produces a technical document outlining requirements and approaches for the coding task.
- **Code Generation:** Writes Python code based on the generated technical document.
- **Supervisor Agent:** Manages workflow and agent coordination.
- **Pretty Print:** Nicely formats agent messages for terminal output.
- **Extensible:** Easily add new agents or modify workflow.

## Project Structure

```
multi_agent_ai/
├── pyproject.toml
├── README.md
├── .python-version
├── .gitignore
├── uv.lock
└── src/
    └── code_writer_agent/
        ├── writeMyCode.py
        ├── .env
        ├── Agents/
        │   ├── coding_agent.py
        │   ├── query_tester_agent.py
        │   ├── state.py
        │   ├── supervisor_agent.py
        │   └── td_writer.py
        ├── LLM/
        │   └── langchain_ollama_model.py
        ├── PPrint/
        │   └── pretty_print.py
        └── Router/
            └── router.py
```

## Agents Overview

- **Query Tester Agent:** Checks if the user query is related to code writing.
- **Technical Document Writer Agent:** Generates a technical document for the coding task.
- **Coding Agent:** Writes Python code based on the technical document.
- **Supervisor Agent:** Decides which agent to call next based on the current state.

## How It Works

1. **User Input:** The user enters a query in the terminal.
2. **Query Tester Agent:** Determines if the query is code-related.
3. **Supervisor Agent:** Routes the workflow based on the query type and current state.
4. **Technical Document Writer Agent:** If needed, generates a technical document.
5. **Coding Agent:** If needed, generates code.
6. **Output:** Results are printed in a readable format.

## Getting Started

### Prerequisites

- Python 3.13+
- [Ollama](https://ollama.com/) running with the `llama3.2` model
- [Poetry](https://python-poetry.org/) or `pip` for dependency management

### Installation

1. **Clone the repository:**
   ```sh
   git clone <repo-url>
   cd multi_agent_ai
   ```

2. **Set up Python version:**
   ```sh
   pyenv local 3.13
   ```

3. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   # or, if using poetry
   poetry install
   ```

4. **Configure environment variables:**
   - Copy `.env.example` to `.env` and set any required variables.

### Running the Chatbot

```sh
cd src/code_writer_agent
python writeMyCode.py
```

## Usage

- Type your coding-related query at the prompt.
- Type `quit`, `exit`, or `q` to stop the chatbot.

## Example

```
🤖 Multi-Agent Chatbot Started!
Type 'quit', 'exit', or 'q' to stop the chatbot.
============================================================

👤 You: Write a Python class for a bank account with deposit and withdraw methods.

🔄 Processing your request through the multi-agent workflow...
...
```

## Dependencies

- [langchain-community](https://pypi.org/project/langchain-community/)
- [langchain-ollama](https://pypi.org/project/langchain-ollama/)
- [langgraph](https://pypi.org/project/langgraph/)
- [langgraph-supervisor](https://pypi.org/project/langgraph-supervisor/)
- [pandas](https://pypi.org/project/pandas/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)

## License

This project is licensed under the MIT License.

---