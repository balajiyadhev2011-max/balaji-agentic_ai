from my_tools.multiply_tool import multiply
from my_tools.add import add
from my_tools.subtract import subtract
from my_tools.division import division
from rag.rag_tool import rag_search

tool_router = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "division": division,
    "rag_search": rag_search,
}


def execute_tool(function_name, **kwargs):
    tool = tool_router.get(function_name)

    if tool:
        return tool(**kwargs)

    return "Tool not found"
