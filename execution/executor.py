
from execution.context_manager import ContextManager
from my_tools.tool_router import execute_tool


class Executor:
    def __init__(self, context_manager= None):
        self.context_manager = (
            ContextManager
            if context_manager
            else ContextManager()
        )


    def resolve_parameters(self, params, context_manager):
        """
         Replace variables like $profile
        with actual values from context
        """

        resolved_params = {}

        for key, value in params.items():
            if isinstance(value, str) and value.startswith("$"):
                variable_name =value[1:]
                context_value = context_manager.get(variable_name)


                if context_value is None:
                    raise ValueError(
                        f"Context variable '{variable_name}' not found"
                    )

                resolved_params[key] = context_value

            else:
                resolved_params[key]= value

        return resolved_params

    def execute(self, plan):
        results =[]
        self.context_manager.clear()
    
        for step in plan:

            if "action" not in step:
                raise ValueError("plan step is missing 'action'.")
            
            if "parameters" not in step:
                raise ValueError("plan step is missing 'parameters'.")

            action =step["action"]
            
            parameters = step["parameters"]

            

            

            parameters = self.resolve_parameters(
                parameters,
                self.context_manager
            )
            
            

            try:
            
                result = execute_tool(
                    action,
                    **parameters
                )

                success= True

            except Exception as e:

                result =str(e)
                success = False

            results.append({
                    "action": action,
                    "parameters": parameters,
                    "success": success,
                    "result": result
            })
            
                                       
            output_name = step.get("output")

            if output_name and success:
                self.context_manager.set(
                    output_name, result)
            
            
        return results
    