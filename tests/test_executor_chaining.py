from execution.executor import Executor
from execution.context_manager import ContextManager
from models.router_provider import get_router


def test_executor_chaining():
    context_manager = ContextManager()
    router = get_router()

    executor = Executor(
        context_manager,
        router
    )

    plan =[
        {
        "action":"add",
        "parameters":{
            "a":25,
            "b":15
        },
        "output":"addition_result"
        },
        {
            "action":"multiply",
            "parameters":{
                "a":"$addition_result",
                "b":2
            }
        }
    ]

    result = executor.execute(plan)
    
    assert result[0]["success"] is True
    assert result[1]["success"] is True

    print(result)