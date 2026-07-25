from my_tools.multiply_tool import multiply
from my_tools.add import add
from my_tools.subtract import subtract
from my_tools.division import division
from rag.rag_tool import rag_search
from my_tools.get_profile import get_profile
from my_tools.create_resume import create_resume


Available_Tools = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "division": division,
    "rag_search": rag_search,
    "get_profile": get_profile,
    "create_resume":create_resume,
}

Available_Tools_Names= list(Available_Tools.keys())

def execute_tool(function_name, **kwargs):
    tool = Available_Tools.get(function_name)
    
    if tool:
        return tool(**kwargs)

    if not tool:
        raise ValueError(f"Unknown tool: {function_name}")
    return "Tool not found"
