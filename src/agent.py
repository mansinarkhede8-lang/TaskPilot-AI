# TaskPilot AI
# Main agent implementation

from llm import ask_llm
from tools import TOOLS
from memory import load_memory, save_memory


def run_agent(user_input):
    """Process a user request using the AI model."""

    history = load_memory()

    prompt = f"""
    You are TaskPilot AI, a helpful autonomous AI agent.

    Available tools:
    {list(TOOLS.keys())}

    Previous conversation:
    {history}

    User request:
    {user_input}

    Decide how to respond.
    If a tool is needed, specify its name and arguments.
    Otherwise, answer directly.
    """

    response = ask_llm(prompt)

    save_memory("user", user_input)
    save_memory("assistant", response)

    return response
