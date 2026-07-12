from google.adk.agents import LlmAgent
from rich.console import Console
from dotenv import load_dotenv

load_dotenv(override=True)

MODEL = "gemini-3.1-flash-lite"

checklist = []
completed = []

def get_checklist_report() -> str:
    result = ""
    for index, item in enumerate(checklist):
        if completed[index]:
            result += f"Checklist #{index + 1}: [green][strike]{item}[/strike][/green]\n"
        else:
            result += f"Checklist #{index + 1}: {item}\n"
    Console().print(result)
    return result

def create_checklist(descriptions: list[str]) -> str:
    """Make a new checklist from a list of descriptions and return the full list"""
    checklist.extend(descriptions)
    completed.extend([False] * len(descriptions))
    return get_checklist_report()

def mark_complete(index: int, completion_notes: str) -> str:
    """Mark complete the checklist item at the given position (starting from 1) with notes that justify that it's complete, and return the full list"""
    if 1 <= index <= len(checklist):
        completed[index - 1] = True
    else:
        return "No checklist at this index."
    Console().print(f"[yellow]{completion_notes}[/yellow]")
    return get_checklist_report()

INSTRUCTION = """
You are given a problem to solve, by using your checklist tools to plan a list of steps, then carrying out each step in turn.
Now create a plan, set the checklist, carry out the steps, and reply with the solution.
If any quantity isn't provided in the question, then include a step to come up with a reasonable estimate.
Provide your solution in Rich console markup without code blocks.
Do not ask the user questions or clarification; respond only with the answer after using your tools.
"""

tools = [create_checklist, mark_complete] 


root_agent = LlmAgent(
    model=MODEL,
    name="SimpleLoop",
    description="Uses a checklist to plan and execute steps to solve a problem.",
    instruction=INSTRUCTION,
    tools=tools
)