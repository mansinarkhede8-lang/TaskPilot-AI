
from src.llm import ask_llm
from src.tools import (
    calculator,
    get_current_datetime,
    analyze_text
)
from src.memory import load_memory, save_memory


def run_agent(user_input):
    """Run TaskPilot AI with available tools."""

    history = load_memory()

    prompt = f"""
    You are TaskPilot AI, a helpful AI agent.

    Your available tools are:
    1. calculator: Basic mathematical calculations.
    2. get_current_datetime: Get current date and time.
    3. analyze_text: Analyze text statistics.

    Previous conversation:
    {history}

    User request:
    {user_input}

    Use a tool when it is useful.
    Explain your result clearly.
    Do not claim a tool was used unless it was executed.
    """

    available_tools = [
        calculator,
        get_current_datetime,
        analyze_text
    ]

    response = ask_llm(
        prompt,
        tools=available_tools
    )

    save_memory("user", user_input)
    save_memory("assistant", response)

    return response
