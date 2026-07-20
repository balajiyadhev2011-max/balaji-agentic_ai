from my_tools.multiply_tool import multiply
from my_tools.add import add
from my_tools.subtract import subtract
from my_tools.division import division

tool_router={
    "add":add,
    "subtract":subtract,
    "multiply":multiply,
    "division":division

}

def execute_tool(function_name, a,b):
    tool = tool_router.get(function_name)

    if tool:
        return tool(a,b)

    return"Tool not found"