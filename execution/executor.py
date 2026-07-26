
from my_tools.tool_router import execute_tool


class Executor:
    def __init__(self):
        self.context ={}


    def resolve_parameters(self, params, context):
        """
         Replace variables like $profile
        with actual values from context
        """

        resolved_params = {}

        for key, value in params.items():
            if isinstance(value, str) and value. startswith("$"):
                variable_name =value[1:]
                resolved_params[key] = context.get(variable_name)

            else:
                resolved_params[key]= value

        return resolved_params

    def execute(self, plan):
        results =[]
        context ={}
    
        for step in plan:

            action =step["action"]
            
            parameters = step.get("parameters", {})

            parameters =self.resolve_parameters(
                parameters,
                context
            )
             
            
            result =execute_tool(action, **parameters)    

            if "output" in step:
                context[step["output"]] = result

            results.append(result)

        return results
