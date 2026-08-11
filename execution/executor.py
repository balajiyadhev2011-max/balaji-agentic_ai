from fastapi import params
from my_tools.tool_router import Available_Tools
from execution.context_manager import ContextManager
import inspect



class Executor:
    def __init__(self, context_manager, router):

        self.router= router
        self.context_manager = (
            context_manager
            if context_manager
            else ContextManager()
        )
        print("SETTING CONTEXT:")

        print("BEFORE RESOLVE:")
        print(params)

        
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
                        f"Missing Context: {variable_name}, keeping original value"
                    )

                resolved_params[key] = context_value

            else:
                resolved_params[key]= value

        return resolved_params

    def execute(self, plan):

        print("EXECUTOR RECEIVED PLAN:")
        print(plan)
        results =[]
        self.context_manager.clear()

        print("FULL PLAN:")
        

        for step in plan:

            
            if "action" not in step:
                raise ValueError("plan step is missing 'action'.")
            
            if "parameters" not in step:
                raise ValueError("plan step is missing 'parameters'.")

            action =step["action"]
            
            parameters = step["parameters"]

            print(f"\nExecuting action: {action}")
            print("Current context:", self.context_manager.all())


            parameters = self.resolve_parameters(
                parameters,
                self.context_manager
            )
            
            try:

                tool= Available_Tools[action]
            

                if "router" in inspect.signature(tool).parameters:
                    result = tool(
                        router = self.router,
                        **parameters
            )
                else:
                    result = tool(**parameters)     
     

                success= True

                print("Tool result:", result)
                print("Success:", success)

            except Exception as e:
                print("ERROR:", e)

                result =str(e)
                success = False

            results.append({
                    "action": action,
                    "parameters": parameters,
                    "success": success,
                    "result": result
            })

            self.context_manager.set(
                f"{action}_result",
                result
            )

            
                                                    
            output_name = step.get("output")
            print("output_name=", output_name)
            print("success =", success)

        # 
        # temporary
            if output_name and success:

                self.context_manager.set(
                    output_name,
                    result
            )
                print("SETTING CONTEXT:")
                print(result)
                print("CURRENT CONTEXT:")
                print(self.context_manager.all())
                
        return results
    