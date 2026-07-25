
from my_tools import get_profile
from my_tools.tool_router import execute_tool


class Executor:

    def execute(self, plan):
        results =[]
        context ={}

        for step in plan:

            action =step["action"]
            params =step["parameters"]

            if action == "create_resume":
                params["profile"] = context.get("profile")

            
            result =execute_tool(action, **params)    

            if action =="get_profile":
                context["profile"] = result

            results.append(result)

        return results
