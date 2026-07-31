from execution.executor import Executor

executor = Executor()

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

print(result)