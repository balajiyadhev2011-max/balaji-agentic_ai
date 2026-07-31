import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).parent.parent)
)

from models.llm_router import LLMRouter
from planning.planner import Planner
from execution.executor import Executor


router =LLMRouter()
planner=Planner(router)
executor =Executor()

task ="calculate 25+15"

plan =planner.create_plan(task)

print("PLAN:")
print(plan)

result = executor.execute(plan)

print("RESULT:")
print(result)