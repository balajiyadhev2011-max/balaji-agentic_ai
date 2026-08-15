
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

        results = []
        self.context_manager.clear()

        print("FULL PLAN:")

        failed_outputs = set()

        for step in plan:

            if "action" not in step:
                raise ValueError("plan step is missing 'action'.")

            if "parameters" not in step:
                raise ValueError("plan step is missing 'parameters'.")

            action = step["action"]
            parameters = step["parameters"]

            print(f"\nExecuting action: {action}")
            print("Current context:", self.context_manager.all())

            # -----------------------------------------
            # Check whether this step depends on
            # a previous failed output
            # -----------------------------------------
                        # -----------------------------------------
            # Check whether this step depends on
            # a previous failed output
            # -----------------------------------------
            dependency_failed = False

            for key, value in parameters.items():

                if isinstance(value, str) and value.startswith("$"):

                    variable_name = value[1:]

                    if variable_name in failed_outputs:
                        dependency_failed = True

                        print(
                            f"SKIPPING {action}: "
                            f"dependency '{variable_name}' failed."
                        )

                        break

            # -----------------------------------------
            # Check previous action failure
            # -----------------------------------------
            if results:

                previous_result = results[-1]

                if previous_result["success"] is False:

                    dependency_failed = True

                    print(
                        f"SKIPPING {action}: "
                        f"previous action "
                        f"'{previous_result['action']}' failed."
                    )

            # -----------------------------------------
            # Skip dependent action
            # -----------------------------------------
            if dependency_failed:

                result = "Skipped because dependency failed."

                success = False

                results.append({
                    "action": action,
                    "parameters": parameters,
                    "success": success,
                    "result": result
                })

                continue

            # -----------------------------------------
            # Resolve parameters
            # -----------------------------------------
            try:

                parameters = self.resolve_parameters(
                    parameters,
                    self.context_manager
                )

                # -----------------------------------------
                # Get tool
                # -----------------------------------------
                tool = Available_Tools[action]

                # -----------------------------------------
                # Execute tool
                # -----------------------------------------
                if "router" in inspect.signature(tool).parameters:

                    result = tool(
                        router=self.router,
                        **parameters
                    )

                else:

                    result = tool(**parameters)

                # -----------------------------------------
                # IMPORTANT:
                # Respect tool's own success field
                # -----------------------------------------
                if isinstance(result, dict) and "success" in result:

                    success = result["success"] is True

                else:

                    success = True

                print("Tool result:", result)
                print("Success:", success)

            except Exception as e:

                print("ERROR:", e)

                result = str(e)
                success = False

            # -----------------------------------------
            # Store execution result
            # -----------------------------------------
            results.append({
                "action": action,
                "parameters": parameters,
                "success": success,
                "result": result
            })

            # -----------------------------------------
            # Store generic action result
            # -----------------------------------------
            self.context_manager.set(
                f"{action}_result",
                result
            )

            output_name = step.get("output")

            print("output_name =", output_name)
            print("success =", success)

            # -----------------------------------------
            # Store output only when successful
            # -----------------------------------------
            if output_name and success:

                context_value = result

                if (
                    isinstance(result, dict)
                    and output_name in result
                ):
                    context_value = result[output_name]

                self.context_manager.set(
                    output_name,
                    context_value
                )

                print("SETTING CONTEXT:")
                print(result)

                print("CURRENT CONTEXT:")
                print(
                    self.context_manager.all()
                )

            # -----------------------------------------
            # Remember failed output
            # -----------------------------------------
            if output_name and not success:

                failed_outputs.add(output_name)

                print(
                    f"FAILED OUTPUT REGISTERED: {output_name}"
                )

        return results
        