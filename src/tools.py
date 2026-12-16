
from datetime import datetime


def calculator(expression: str):
    """Perform basic mathematical calculations."""

    allowed = set("0123456789+-*/(). ")

    if not expression or not set(expression) <= allowed:
        return "Invalid mathematical expression."

    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return result
    except Exception:
        return "Unable to calculate the expression."


def get_current_datetime():
    """Get the current date and time."""

    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


def analyze_text(text: str):
    """Analyze basic information about a text."""

    return {
        "characters": len(text),
        "words": len(text.split()),
        "sentences": len([
            s for s in text.split(".") if s.strip()
        ])
    }


# Registry of available tools
TOOLS = {
    "calculator": calculator,
    "get_current_datetime": get_current_datetime,
    "analyze_text": analyze_text
}
