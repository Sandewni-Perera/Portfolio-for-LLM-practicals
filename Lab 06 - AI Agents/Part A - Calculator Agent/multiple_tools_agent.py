
import os
import subprocess
import platform
from datetime import datetime

import psutil
import pyautogui
import pygetwindow as gw

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage


# Initialize LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# TOOL 1: Date and Time
@tool
def get_date_time() -> str:
    """Get the current date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# TOOL 2: Notepad
@tool
def open_notepad_and_write(text: str) -> str:
    """Open Windows Notepad and write the given text."""

    subprocess.Popen(["notepad.exe"])

    import time
    time.sleep(2)

    windows = gw.getWindowsWithTitle("Notepad")

    if windows:
        windows[0].activate()
        time.sleep(1)
        pyautogui.write(text, interval=0.05)

        return "Text written successfully in Notepad."

    return "Could not find Notepad window."


# TOOL 3: File Search
@tool
def search_files(directory: str, extension: str) -> str:
    """Search for files with a given extension in a directory."""

    if not os.path.isdir(directory):
        return "Directory does not exist."

    found_files = []

    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.lower().endswith(extension.lower()):
                found_files.append(os.path.join(root, file))

    return "\n".join(found_files) if found_files else "No matching files found."



# TOOL: File Creation
@tool
def create_text_file(directory: str, filename: str, content: str) -> str:
    """Create a text file with the given content in a directory.
    Creates the directory if it does not exist."""

    try:
        os.makedirs(directory, exist_ok=True)

        if os.path.basename(filename) != filename:
            return "Invalid filename."

        if not filename.endswith(".txt"):
            return "Please provide a .txt filename."

        file_path = os.path.join(directory, filename)

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)

        return f"File created successfully: {file_path}"

    except Exception as e:
        return f"File creation error: {e}"

# TOOL 5: System Information
@tool
def get_system_information() -> str:
    """Retrieve operating system, processor and memory information."""

    os_name = platform.system()
    os_version = platform.version()
    processor = platform.processor()

    total_memory = round(
        psutil.virtual_memory().total / (1024 ** 3), 2
    )

    available_memory = round(
        psutil.virtual_memory().available / (1024 ** 3), 2
    )

    return (
        f"Operating System: {os_name}\n"
        f"OS Version: {os_version}\n"
        f"Processor: {processor}\n"
        f"Total RAM: {total_memory} GB\n"
        f"Available RAM: {available_memory} GB"
    )


print("additional tools created")


@tool
def calculator_tool(expression: str) -> str:
    """Open Windows Calculator and enter a mathematical expression."""

    subprocess.Popen(["calc.exe"])
    import time
    time.sleep(3)

    windows = gw.getWindowsWithTitle("Calculator")

    if not windows:
        return "Calculator window not found."

    calculator = windows[0]
    calculator.activate()
    time.sleep(1)

    pyautogui.write(expression, interval=0.2)
    pyautogui.press("enter")

    return f"Entered {expression} in Windows Calculator."

tools = [
    calculator_tool,
    get_date_time,
    open_notepad_and_write,
    search_files,
    create_text_file,
    get_system_information
]

# Register tools with the LLM
llm_with_tools = llm.bind_tools(tools)

# Create a tool lookup dictionary
tool_map = {
    tool.name: tool for tool in tools
}


# Agent execution function
def run_agent(user_query):

    messages = [
        HumanMessage(content=user_query)
    ]

    response = llm_with_tools.invoke(messages)
    messages.append(response)

    while response.tool_calls:

        for tool_call in response.tool_calls:

            tool_name = tool_call["name"]
            tool_args = tool_call["args"]

            print(f"\nExecuting tool: {tool_name}")

            selected_tool = tool_map.get(tool_name)

            if selected_tool:
                result = selected_tool.invoke(tool_args)
            else:
                result = "Tool not found."

            print("Tool result:", result)

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call["id"]
                )
            )

        response = llm_with_tools.invoke(messages)
        messages.append(response)

    print("\nAI Agent:", response.content)


# Start the chat
print("\nMultiple Tools AI Agent is ready!")

while True:

    query = input("\nYou: ")

    if query.lower().strip() == "exit":
        print("Agent stopped.")
        break

    run_agent(query)
