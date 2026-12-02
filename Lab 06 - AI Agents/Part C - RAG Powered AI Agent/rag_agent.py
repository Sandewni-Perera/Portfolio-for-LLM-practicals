
import ast
import operator
import sqlite3
from pathlib import Path

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import (
    HumanMessage,
    SystemMessage,
    ToolMessage
)

from rag_system import search_knowledge_base


#  FILE PATHS 

BASE_DIR = Path(__file__).parent
PROJECT_DIR = BASE_DIR.parent
MEMORY_DB = PROJECT_DIR / "agent_memory.db"


#CALCULATOR TOOL 

@tool
def calculator(expression: str) -> str:
    """Calculate a mathematical expression."""

    allowed_operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.USub: operator.neg
    }

    def calculate(node):

        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in allowed_operators:
            return allowed_operators[type(node.op)](
                calculate(node.left),
                calculate(node.right)
            )

        if isinstance(node, ast.UnaryOp) and type(node.op) in allowed_operators:
            return allowed_operators[type(node.op)](
                calculate(node.operand)
            )

        raise ValueError("Unsupported mathematical expression")

    try:
        tree = ast.parse(expression, mode="eval")
        return str(calculate(tree.body))

    except Exception as error:
        return f"Calculation error: {error}"


# MEMORY SEARCH TOOL 
@tool
def memory_search(query: str) -> str:
    """Search saved information in the SQLite memory database."""

    if not MEMORY_DB.exists():
        return "Memory database not found."

    try:
        connection = sqlite3.connect(str(MEMORY_DB))
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT memory
            FROM memories
            WHERE memory LIKE ?
            ORDER BY id DESC
            LIMIT 5
            """,
            (f"%{query}%",)
        )

        results = cursor.fetchall()
        connection.close()

        if not results:
            return "No matching memories found."

        return "\n".join(row[0] for row in results)

    except sqlite3.Error as error:
        return f"Memory search error: {error}"


#  RAG SEARCH TOOL
@tool
def rag_search(question: str) -> str:
    """Search the university knowledge base for relevant information."""

    try:
        return search_knowledge_base(question)

    except Exception as error:
        return f"RAG search error: {error}"


# REGISTER TOOLS
tools = [
    calculator,
    memory_search,
    rag_search
]


#  INITIALISE AI MODEL 

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

llm_with_tools = llm.bind_tools(tools)


# CONVERSATION 

messages = [
    SystemMessage(
        content=(
            "You are a helpful university AI assistant. "
            "Use the calculator tool for mathematical calculations. "
            "Use memory_search for saved personal information. "
            "Use rag_search for questions about university documents. "
            "Use the retrieved tool results to answer accurately. "
            "Do not invent information."
        )
    )
]


# CHAT LOOP

print("\nPart C RAG AI Agent is ready!")
print("Available tools: Calculator, Memory Search, RAG Search")
print("Type 'exit' to stop.\n")


while True:

    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print("Agent stopped.")
        break

    if not user_input:
        continue

    messages.append(HumanMessage(content=user_input))

    try:

        for _ in range(5):

            response = llm_with_tools.invoke(messages)

            messages.append(response)

            # If no tool is needed, display the answer
            if not response.tool_calls:

                print("\nAgent:", response.content, "\n")
                break

            # Execute requested tools
            for tool_call in response.tool_calls:

                selected_tool = next(
                    (
                        item for item in tools
                        if item.name == tool_call["name"]
                    ),
                    None
                )

                if selected_tool is None:
                    result = "Requested tool was not found."

                else:
                    result = selected_tool.invoke(
                        tool_call["args"]
                    )

                print(f"[Tool used: {tool_call['name']}]")

                messages.append(
                    ToolMessage(
                        content=str(result),
                        tool_call_id=tool_call["id"]
                    )
                )

        else:
            print("Agent: I couldn't complete that request. Please try again.")

    except Exception as error:

        print("Error:", error)
