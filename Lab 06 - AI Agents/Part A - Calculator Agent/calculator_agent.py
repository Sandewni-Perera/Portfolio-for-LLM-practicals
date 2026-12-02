
import subprocess
import time
import pyautogui
import pygetwindow as gw

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage


# Initialize the LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# Create the Calculator Tool
@tool
def calculator_tool(expression: str) -> str:
    """Open Windows Calculator and automatically enter
    a mathematical expression such as 25*4."""

    print("Opening Windows Calculator...")

    # Open Calculator
    subprocess.Popen(["calc.exe"])
    time.sleep(3)

    # Find Calculator window
    windows = gw.getWindowsWithTitle("Calculator")

    if not windows:
        return "Could not find Windows Calculator."

    calculator = windows[0]
    calculator.activate()
    time.sleep(1)

    # Enter expression
    pyautogui.write(expression, interval=0.2)
    pyautogui.press("enter")

    return f"Entered {expression} in Windows Calculator."


# Register the tool with the LLM
tools = [calculator_tool]

llm_with_tools = llm.bind_tools(tools)


# Implement the Agent Execution Loop
def run_agent(user_query):

    messages = [
        HumanMessage(content=user_query)
    ]

    response = llm_with_tools.invoke(messages)
    messages.append(response)

    # Execute requested tools
    while response.tool_calls:

        for tool_call in response.tool_calls:

            print("AI selected tool:", tool_call["name"])

            if tool_call["name"] == "calculator_tool":
                result = calculator_tool.invoke(
                    tool_call["args"]
                )
            else:
                result = "Unknown tool."

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call["id"]
                )
            )

        response = llm_with_tools.invoke(messages)
        messages.append(response)

    print("\nAI Agent:", response.content)


# Run and test
print("Calculator AI Agent is ready")

while True:

    query = input("\nYou: ")

    if query.lower() == "exit":
        print("Agent stopped.")
        break

    run_agent(query)
