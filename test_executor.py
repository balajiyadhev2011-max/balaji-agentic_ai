
from planning.planner import Planner
from execution.executor import Executor

planner=Planner()
executor =Executor()

task ="calculate 25+15"

plan =planner.create_plan(task)

print("PLAN:")
print(plan)

result = executor.execute(plan)

print("RESULT:")
print(result)