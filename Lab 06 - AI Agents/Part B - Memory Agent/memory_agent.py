
import sqlite3
import ast
import operator
from pathlib import Path

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage, SystemMessage


DB_PATH = Path(__file__).with_name("agent_memory.db")


# DATABASE

def initialize_database():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                memory TEXT NOT NULL UNIQUE,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_memory(memory):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT OR IGNORE INTO memories (memory) VALUES (?)",
            (memory,)
        )
    return "Memory saved successfully!"


def find_memories(query):
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(
            "SELECT memory FROM memories WHERE memory LIKE ?",
            (f"%{query}%",)
        )
        return [row[0] for row in cursor.fetchall()]


# MEMORY SEARCH TOOL

@tool
def memory_search_tool(query: str) -> str:
    """Search the permanent memory database for saved information."""

    results = find_memories(query)

    if results:
        return "\n".join(results)

    return "No matching memories found."


# CALCULATOR TOOL

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}


def calculate(node):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value

    if isinstance(node, ast.BinOp):
        op_type = type(node.op)

        if op_type not in OPERATORS:
            raise ValueError("Operator not allowed.")

        left = calculate(node.left)
        right = calculate(node.right)

        if isinstance(node.op, ast.Pow) and abs(right) > 10:
            raise ValueError("Exponent too large.")

        return OPERATORS[op_type](left, right)

    if isinstance(node, ast.UnaryOp):
        op_type = type(node.op)

        if op_type not in OPERATORS:
            raise ValueError("Operator not allowed.")

        return OPERATORS[op_type](calculate(node.operand))

    raise ValueError("Invalid expression.")


@tool
def calculator_tool(expression: str) -> str:
    """Calculate mathematical expressions such as 25 * 4."""

    try:
        if len(expression) > 100:
            return "Expression too long."

        tree = ast.parse(expression, mode="eval")
        return str(calculate(tree.body))

    except ZeroDivisionError:
        return "Cannot divide by zero."

    except Exception as error:
        return f"Calculation error: {error}"


# AI MODEL AND TOOLS

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

tools = [calculator_tool, memory_search_tool]
llm_with_tools = llm.bind_tools(tools)

tool_map = {item.name: item for item in tools}

system_message = SystemMessage(
    content=(
        "You are a helpful AI assistant.\n"
        "Use calculator_tool for calculations.\n"
        "Use memory_search_tool to retrieve saved information.\n"
        "When a memory tool returns matching information, use it "
        "to answer the user accurately.\n"
        "Never claim information was not found if the tool returned it.\n"
        "Use conversation history for questions about earlier messages.\n"
        "Never invent memories."
    )
)


# AGENT

def run_agent(user_input, chat_history):

    messages = [
        system_message,
        *chat_history,
        HumanMessage(content=user_input)
    ]

    for _ in range(5):
        response = llm_with_tools.invoke(messages)

        if not response.tool_calls:
            chat_history.append(HumanMessage(content=user_input))
            chat_history.append(response)
            return response.content

        messages.append(response)

        for tool_call in response.tool_calls:
            name = tool_call["name"]
            arguments = tool_call["args"]
            tool_id = tool_call["id"]

            if name in tool_map:
                result = tool_map[name].invoke(arguments)
            else:
                result = "Tool not found."

            print(f"\n[Tool Used: {name}]")
            print(f"[Tool Result: {result}]")

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=tool_id
                )
            )

    return "I could not complete that request. Please try again."


# SAVE USER INFORMATION

def remember_user_information(user_input):

    text = user_input.strip()
    lower_text = text.lower()

    if lower_text.startswith("my name is "):
        save_memory(text)
        return True

    if lower_text.startswith("remember that "):
        save_memory(text)
        return True

    return False


# CHAT PROGRAM

def main():

    initialize_database()

    
    print("       MEMORY AI AGENT")
    print("Model: llama3.2:3b")
    print("Tools: Calculator and Memory Search")
    print("Type 'exit' to stop.")
    

    chat_history = []

    while True:

        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("AI Agent: Goodbye!")
            break

        if not user_input:
            continue

        if remember_user_information(user_input):
            print("AI Agent: I have saved that information.\n")
            continue

        # Direct lookup for the user's saved name
        if "what is my name" in user_input.lower():
            results = find_memories("My name is")

            if results:
                names = []
                for memory in results:
                    name = memory[len("My name is"):].strip().rstrip(".")
                    if name and name.lower() not in [n.lower() for n in names]:
                        names.append(name)

                if names:
                    answer = "Your name is " + ", ".join(names) + "."
                else:
                    answer = "I couldn't find your name in memory."
            else:
                answer = "I couldn't find your name in memory."

            chat_history.append(HumanMessage(content=user_input))
            chat_history.append(
                HumanMessage(content=f"Answer: {answer}")
            )

            print("\nAI Agent:", answer, "\n")
            continue

        try:
            answer = run_agent(user_input, chat_history)
            print("\nAI Agent:", answer, "\n")

        except Exception as error:
            print("\nError:", error)
            print("Make sure Ollama is running and the model is installed.\n")


if __name__ == "__main__":
    main()
